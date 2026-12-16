import argparse
from dataclasses import dataclass

@dataclass
class ActorConfig:
    actor_id: str = "actor_0"
    frame_host: str = "127.0.0.1"
    frame_port: int = 9999
    ue_host: str = "127.0.0.1"
    action_port: int = 12345
    event_port: int = 12346
    max_episodes: int = 0
    opponent_mode: str = "unknown"
    bot_level: int = 0

def parse_actor_config() -> ActorConfig:
    parser = argparse.ArgumentParser()

    parser.add_argument("--actor-id", default="actor_0")
    parser.add_argument("--frame-host", default="127.0.0.1")
    parser.add_argument("--frame-port", type=int, default=9999)
    parser.add_argument("--ue-host", default="127.0.0.1")
    parser.add_argument("--action-port", type=int, default=12345)
    parser.add_argument("--event-port", type=int, default=12346)
    parser.add_argument(
        "--max-episodes",
        type=int,
        default=0,
        help="Maximum completed episodes; 0 means unlimited.",
    )
    parser.add_argument(
        "--opponent-mode",
        type=str,
        choices=["manual", "bot", "unknown"],
        default=None,
        help="Opponent type",
    )

    parser.add_argument(
        "--bot-level",
        type=int,
        choices=[0, 1, 2, 3, 4],
        default=0,
        help="Bot level; 0 means not applicable or unknown",
    )

    args = parser.parse_args()

    opponent_mode = args.opponent_mode

    # 相容只提供 --bot-level 的啟動方式
    if opponent_mode is None:
        opponent_mode = (
            "bot" if args.bot_level > 0 else "unknown"
        )

    if opponent_mode == "bot":
        if args.bot_level not in {1, 2, 3, 4}:
            parser.error(
                "Bot mode requires --bot-level 1~4"
            )

    elif args.bot_level != 0:
        parser.error(
            "Manual/unknown mode requires bot-level=0"
        )

    if args.max_episodes < 0:
        parser.error("--max-episodes must be >= 0")

    return ActorConfig(
        actor_id=args.actor_id,
        frame_host=args.frame_host,
        frame_port=args.frame_port,
        ue_host=args.ue_host,
        action_port=args.action_port,
        event_port=args.event_port,
        max_episodes=args.max_episodes,
        opponent_mode=opponent_mode,
        bot_level=args.bot_level,
    )