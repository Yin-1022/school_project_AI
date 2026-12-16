import time

from pythonosc import dispatcher, osc_server
from pythonosc.udp_client import SimpleUDPClient
from dataclasses import dataclass
from latency_audit import trace_latency
import threading
import socket
import numpy as np
import cv2

@dataclass(frozen=True)
class ActionEvent:
    event_type: str
    command_id: int | None
    payload: tuple
    received_at: float

ATT1_DURATION_SEC = 52 / 30.0
ATT2_DURATION_SEC = 69 / 30.0
ATTACK_TIMEOUT_MARGIN_SEC = 0.15

_COMMAND_ID = 0
_COMMAND_ID_LOCK = threading.Lock()

def next_command_id() -> int:
    global _COMMAND_ID

    with _COMMAND_ID_LOCK:
        _COMMAND_ID += 1
        return _COMMAND_ID

def split_command_id(args):
    if (
        args
        and isinstance(args[-1], int)
        and not isinstance(args[-1], bool)
        and args[-1] > 0
    ):
        return args[:-1], args[-1]

    return args, None

def append_action_event(
    event_state,
    event_type: str,
    args,
) -> ActionEvent:
    payload, command_id = split_command_id(args)

    event = ActionEvent(
        event_type=event_type,
        command_id=command_id,
        payload=tuple(payload),
        received_at=time.monotonic(),
    )

    queue = event_state["action_events"]
    if queue.maxlen is not None and len(queue) >= queue.maxlen:
        event_state["action_event_overflow"] = (
            event_state.get("action_event_overflow", 0) + 1
        )

    queue.append(event)

    return event

def receive_from_ue(UE_EVENT_LOCK, UE_EVENT_STATE, event_audit, pending_combat, ground_truth_audit, event_port=12346):
    def on_jump_event(address, *args):
        with UE_EVENT_LOCK:
            event = append_action_event(UE_EVENT_STATE, address.lstrip("/"), args)
        print(f"[← UE] #{event.command_id} {address} args: {event.payload}")

    def on_att1_start(address, *args):
        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE,
                "att1start",
                args,
            )
                        
        print(f"[← UE] #{event.command_id}Boss普攻開始！args: {event.payload}\n")

    def on_att1_end(address, *args):
        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE,
                "att1end",
                args,
            )
                        
        print(f"[← UE] #{event.command_id} Boss普攻結束！args: {event.payload}\n")

    def on_att2_start(address, *args):
        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE,
                "att2start",
                args,
            )
                        
        print(
            f"[← UE] #{event.command_id} "
            f"Boss技能1開始！args: {event.payload}\n"
        )

    def on_att2_end(address, *args):
        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE,
                "att2end",
                args,
            )

        print(
            f"[← UE] #{event.command_id} "
            f"Boss技能1結束！args: {event.payload}\n"
        )

    def on_fallback(address, *args):
        print(f"[← UE] 未知訊息 {address}，args: {args}\n")

    def on_boss_hit(address, *args):
        if not args:
            return
        
        health = float(args[0])
        with UE_EVENT_LOCK:
            event_audit.player_hits_on_boss_raw += 1
            damage = event_audit.record_boss_health(health)
            pending_combat.boss_hit_count += 1
            pending_combat.boss_damage += damage
        print(f"[← UE] Boss受傷！ Hp={health:.1f}, damage={damage:.1f}\n")

        if health <= 0:
            # Boss dead = Player win
            set_episode_result(result=-1,source="boss_health<=0",)

    def on_health_changed(address, *args):
        if not args:
            return
        
        health = args[0]
        with UE_EVENT_LOCK:
            event_audit.boss_hits_on_player_raw += 1
            damage = event_audit.record_player_health(health)
            pending_combat.player_hit_count += 1
            pending_combat.player_damage += damage
        print(f"[← UE] 玩家受傷！ Hp={health:.1f}, damage={damage:.1f}\n")

        if health <= 0:
            # Player dead = Boss win
            set_episode_result(result=1,source="player_health<=0",)

    def on_player_use_hpitem(address, *args):
        if not args:
            return

        health = float(args[0])

        with UE_EVENT_LOCK:
            previous_health = event_audit.final_player_health
            event_audit.record_player_health(health)

        healing = max(0.0, health - previous_health)

        print(
            f"[← UE] 玩家補血！ "
            f"Hp={health:.1f}, healing={healing:.1f}"
        )

    def on_enemy_status(address, *args):
        if len(args) < 3:
            print(f"[GT warning] Missing command ID: {args}")
            return

        can_see = bool(args[0])
        distance = float(args[1])

        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE,
                "enemy/status",
                args,
            )

        print(
            f"[GT] #{event.command_id} "
            f"visible={can_see}, "
            f"distance={distance:.2f}"
        )

    def on_enemy_distance(address, *args):
        print(f"[GT legacy distance] args: {args}")

    def on_episode_done(address, *args):
        print(f"[← UE] 回合結束！args: {args}\n")

    def on_aigame_start(address, *args):
        with UE_EVENT_LOCK:
            UE_EVENT_STATE["episode_start_pulse"] = True
        print(f"[← UE] 回合開始！args: {args}\n")

    def game_win(address, *args):
        # Player win = Boss loss
        set_episode_result(
            result=-1,
            source="/game_win",
        )

    def game_lost(address, *args):
        # Player lost = Boss win
        set_episode_result(
            result=1,
            source="/game_lost",
        )

    def set_episode_result(result: int, source: str):
        with UE_EVENT_LOCK:
            # 避免 health=0、game_lost、disconnect 前後重複 terminal
            if UE_EVENT_STATE["episode_done_flag"]:
                return

            UE_EVENT_STATE["episode_done_flag"] = True
            UE_EVENT_STATE["episode_result"] = result

        result_name = "Boss win" if result > 0 else "Boss loss"
        print(f"[UE terminal] {result_name} detected from {source}")

    def on_cantmove(address, *args):
        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE,
                "cantmove",
                args,
            )
                        
        print(f"[← UE] #{event.command_id} Boss cant move! args: {args}")

    def on_act_start(address, *args):
        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE,
                "actstart",
                args,
            )

        print(
            f"[← UE] #{event.command_id} "
            f"Action start! args: {event.payload}"
        )

    def on_act_end(address, *args):
        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE,
                "actend",
                args,
            )

        print(
            f"[← UE] #{event.command_id} "
            f"Action end! args: {event.payload}"
        )

    def on_act_running(address, *args):
        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE,
                "actrunning",
                args,
            )

        print(
            f"[← UE] #{event.command_id} "
            f"Action running"
        )

    def on_act_abort(address, *args):
        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE,
                "act_abort",
                args,
            )

        print(
            f"[← UE] #{event.command_id} "
            f"Action aborted! "
            f"args: {event.payload}"
        )

    def on_act_ready(address, *args):
        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE,
                "actready",
                args,
            )

        print(
            f"[← UE] #{event.command_id} "
            f"Action buffer ready! args: {event.payload}"
        )

    def on_notseeplayer(address, *args):
        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE,
                "notseeplayer",
                args,
            )

        print(f"[← UE] #{event.command_id} Strafe rejected: player not seen! args: {event.payload}")

    def on_strafeleftfail(address, *args):
        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE,
                "strafeleftfail",
                args,
            )
                      
        print(f"[← UE] #{event.command_id} Strafe left failed! args: {event.payload}")

    def on_failtoplayer(address, *args):
        # UE may send an accumulated ID list. Only the final ID
        # identifies this notification (same convention as other events).
        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE, "failtoplayer", args,
            )

        print(f"[← UE] #{event.command_id} Strafe target unavailable! args: {event.payload}")

    def on_timeout(address, *args):
        with UE_EVENT_LOCK:
            event = append_action_event(
                UE_EVENT_STATE,
                "timeout",
                args,
            )

        print(
            f"[← UE] #{event.command_id} "
            f"Action timeout! args: {event.payload}"
        )

    def on_map1(address, *args):
        with UE_EVENT_LOCK:
            UE_EVENT_STATE["current_map"] = "castle"
        print("[← UE] Map: castle map")


    def on_cavemap(address, *args):
        with UE_EVENT_LOCK:
            UE_EVENT_STATE["current_map"] = "cave"
        print("[← UE] Map: cave")

    dp = dispatcher.Dispatcher()
    dp.map("/att1start", on_att1_start)
    dp.map("/att1end", on_att1_end)
    dp.map("/att2start", on_att2_start)
    dp.map("/att2end", on_att2_end)
    for address in ("/jumpattstart", "/jumpattend", "/jumpattcd"):
        dp.map(address, on_jump_event)
    dp.map("/enemy_health", on_boss_hit)
    dp.map("/player_health", on_health_changed)
    dp.map("/player_use_HPitem", on_player_use_hpitem)
    dp.map("/enemy/status", on_enemy_status)
    dp.map("/enemy_distance", on_enemy_distance)
    dp.map("/game_over", on_episode_done)
    dp.map("/aigame_start", on_aigame_start)
    dp.map("/game_win",   game_win)
    dp.map("/game_lost",   game_lost)
    dp.map("/actstart", on_act_start)
    dp.map("/actend", on_act_end)
    dp.map("/actrunning", on_act_running)
    dp.map("/actabort", on_act_abort)
    dp.map("/cantmove", on_cantmove)
    dp.map("/notseeplayer", on_notseeplayer)
    dp.map("/failtoplayer", on_failtoplayer)
    dp.map("/strafeleftfail", on_strafeleftfail)
    dp.map("/actready", on_act_ready)
    dp.map("/timeout", on_timeout)
    dp.map("/map1", on_map1)
    dp.map("/cavemap", on_cavemap)
    dp.set_default_handler(on_fallback)

    server = osc_server.ThreadingOSCUDPServer(("0.0.0.0", event_port), dp)
    server_thread = threading.Thread(target=server.serve_forever, daemon=True)
    server_thread.start()
    print(f"[接收] 監聽 port {event_port}...")

def get_osc_client(host="127.0.0.1", action_port=12345):
    _OSC_CLIENT = SimpleUDPClient(host, action_port)
    return _OSC_CLIENT

def send_action(msg, action_client=None, *, after_id=0) -> int:
    if action_client is None:
        action_client = get_osc_client()

    action_name = msg["action"]
    angle = 0.0

    if action_name == "SearchTurnRight":
        action_name = "SearchTurn"
        angle = 50.0
    elif action_name == "SearchTurnLeft":
        action_name = "SearchTurn"
        angle = -50.0
    elif action_name == "SearchTurn" and "angle" in msg:
        angle = float(msg["angle"])
    elif action_name == "PatrolStepRight":
        action_name = "PatrolStep"
        angle = 50.0
    elif action_name == "PatrolStepLeft":
        action_name = "PatrolStep"
        angle = -50.0
    elif (action_name in {"PatrolStep","PatrolStep_noatt",} and "angle" in msg):
        angle = float(msg["angle"])

    command_id = next_command_id()

    args = [
        action_name,
        float(angle),
        int(command_id),
        int(after_id),
    ]

    trace_latency(
        "action_dispatch",
        command_id=command_id,
        action=action_name,
    )

    action_client.send_message("/enemy/action", args)

    print(
        f"[→ UE] #{command_id} "
        f"{action_name}, {angle}, after_id={after_id}"
    )

    return command_id

def tcp_frame_stream(host='127.0.0.1', frame_port=9999, img_w=192, img_h=192, img_c=3, debug_show=False):
    frame_size = img_w * img_h * img_c

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((host, frame_port))
    server_socket.listen(1)

    print("=== Python 推論伺服器已就緒 ===")

    while True:
        print(f"[等待中] 正在監聽 Port {frame_port}...")
        conn = None
        try:
            conn, addr = server_socket.accept()
            print(f"[已連線] 與 UE 建立連線: {addr}")

            data_buffer = b""
            while True:
                while len(data_buffer) < frame_size:
                    packet = conn.recv(frame_size - len(data_buffer))
                    if not packet:
                        print("[通知] UE 連線中斷")
                        raise ConnectionResetError
                    data_buffer += packet

                frame_data = data_buffer[:frame_size]
                data_buffer = data_buffer[frame_size:]

                frame_rgb = np.frombuffer(frame_data, dtype=np.uint8).reshape((img_h, img_w, img_c))

                # 模型若沿用 OpenCV 訓練資料，建議轉回 BGR
                frame_bgr = cv2.cvtColor(frame_rgb, cv2.COLOR_RGB2BGR)

                conn.sendall(b"OK")
                yield frame_bgr

        except (ConnectionResetError, ConnectionAbortedError, BrokenPipeError):
            print("[系統] 目前連線已中斷，回到監聽狀態")
            yield None
        except KeyboardInterrupt:
            print("[系統] 收到中斷事件，忽略這次中斷並回到監聽狀態")
        finally:
            if conn is not None:
                conn.close()
            if debug_show:
                cv2.destroyAllWindows()

def reset_ue_episode_state(UE_EVENT_LOCK, UE_EVENT_STATE):
    with UE_EVENT_LOCK:
        UE_EVENT_STATE["att1_active"] = False
        UE_EVENT_STATE["att1_start_pulse"] = False
        UE_EVENT_STATE["att1_end_pulse"] = False

        UE_EVENT_STATE["att2_active"] = False
        UE_EVENT_STATE["att2_start_pulse"] = False
        UE_EVENT_STATE["att2_end_pulse"] = False

        UE_EVENT_STATE["att1_deadline"] = None
        UE_EVENT_STATE["att2_deadline"] = None

        UE_EVENT_STATE["episode_start_pulse"] = False
        UE_EVENT_STATE["cantmove_pulse"] = False
        UE_EVENT_STATE["act_active"] = False
        UE_EVENT_STATE["act_start_pulse"] = False
        UE_EVENT_STATE["act_end_pulse"] = False
        UE_EVENT_STATE["notseeplayer_pulse"] = False
        UE_EVENT_STATE["action_events"].clear()
        UE_EVENT_STATE["action_event_overflow"] = 0