# Shared Runtime Migration Spec

本文件說明新版 Shared Runtime 與 UE OSC Protocol 的整合方式，以及 A3C 需要同步修改的內容。

目前 IMPALA 已完成 Command ID Tracking、ID-aware Event Processing、Persistent Movement 與 Transition Integration。

Reference Commit: `d14fb1d`

## 1. Shared Runtime Changes

以下為需要同步更新的共用 Runtime 檔案。

| File | Changes |
|---|---|
| `runtime/types.py` | 新增 Command ID、Persistent Execution State、Execution End Reason |
| `runtime/execution.py` | Command ID Tracking、Persistent Execution Gate、Current / Retiring State、Heartbeat Watchdog |
| `runtime/controller.py` | ID-aware Runtime API、Persistent Movement 設定、Action Abort / Superseded Handling |
| `runtime/attack.py` | Attack Lock 與 Command ID 綁定 |
| `runtime/stuck_recovery.py` | Interrupted Action 的 Recovery Failure Handling |

原有 Recovery、Fallback、Hit Reaction 與 Model Adapter 架構維持不變。

## 2. OSC Protocol

### 2.1 Action Command

新版 `/enemy/action` Payload 由兩個參數增加為三個：

```python
(action_name, float(value), command_id)
```

例如：

```python
("advance_noatt", 0.0, 18)
("PatrolStep_noatt", -50.0, 19)
("SearchTurn", 50.0, 20)
```

Command ID 由 Python OSC Sender 產生，必須在同一個 Runtime Process 中持續遞增。

Episode Reset 或 UE Reconnect 時，不應重置 Command ID Counter。

新版 IMPALA `send_action()` 會回傳此次發送的 Command ID。

A3C Adapter 目前仍回傳 `(action_name, value)`，因此 A3C 可保留原有 Adapter 介面，由 OSC Sender 負責附加 Command ID。

### 2.2 Action Events

| OSC Address | Internal Event Type | 用途 |
|---|---|---|
| `/actstart` | actstart | 動作開始 |
| `/actend` | actend | 動作正常結束 |
| `/actrunning` | actrunning | 持續動作 Heartbeat |
| `/actabort` | act_abort | 動作中斷 |
| `/enemy/status` | enemy/status | 玩家可見性與距離 |
| `/notseeplayer` | notseeplayer | Strafe 執行拒絕 |
| `/cantmove` | cantmove | 移動失敗 |
| `/strafeleftfail` | strafeleftfail | 左側移動失敗 |
| `/att1start` | att1start | Boss 普攻開始 |
| `/att1end` | att1end | Boss 普攻結束 |
| `/att2start` | att2start | Boss 技能1開始 |
| `/att2end` | att2end | Boss 技能1結束 |

一般 Action Event 的最後一個參數為 Command ID。

`/enemy/status` 與 `/actabort` 的 Payload：

```python
(can_see, distance, command_id)
```

注意：UE 部分訊號目前仍可能累積歷史 Arguments，因此 Command ID Parser 暫時採用最後一個正整數，且排除 Boolean 型別。

Health、Damage、Game Result、Map 等全域訊號暫時維持原有協議。

## 3. Event Queue

新版 IMPALA 不再使用 Boolean Pulse 作為 Action Lifecycle 的主要事件處理方式。

OSC Callback 僅負責接收、解析並儲存 Action Events，由 Runtime 主執行緒消費 Queue。

```python
@dataclass(frozen=True)
class ActionEvent:
    event_type: str
    command_id: int | None
    payload: tuple
    received_at: float
```

處理流程：

```text
UE OSC Event
    -> OSC Receiver
    -> Action Event Queue
    -> Main Loop Event Consumer
    -> Runtime / Transition / Diagnostics
```

A3C 若使用自己的 OSC Receiver，需同步實作 ID-aware Event Processing。

若使用新版 `stream_io.py`，則不能繼續依賴原有 Action / Attack Boolean Pulse，因為新版 Callback 已不再更新這些欄位。

Event Queue 的寫入、讀取與清除應使用 Lock 保護。若 Queue Overflow，應視為事件遺失並停止使用該段資料，而非靜默繼續訓練。

## 4. Runtime Initialization

RuntimeController 新增 `persistent_movement` 選項：

```python
runtime = RuntimeController(
    model="A3C",
    action_values=action_values,
    persistent_movement=True,
)
```

`persistent_movement` 預設為 `False`。

- False：維持原本 Atomic Action Execution。
- True：允許指定的 Persistent Movement 在執行期間重新決策。

啟用 Persistent Movement 時，必須同步使用對應的 UE 動作名稱與 Event Processing，不能只開啟此選項。

A3C 的 Model Adapter 與 Policy Action Space 不需要因為此選項直接修改維度。

## 5. Runtime API

### 5.1 Action Lifecycle

```python
runtime.can_send()

runtime.next_action()

runtime.next_action(policy_action)

runtime.on_action_sent(
    action,
    command_id=cid,
)

runtime.on_action_started()

runtime.on_action_ended()

runtime.on_action_aborted(
    command_id=cid,
)
```

`runtime.can_send()` 是允許發送下一個 Command 的主要 Gate，包含 Execution Gate 與 Attack Guard。

Persistent Movement 啟用後，`execution.state.busy=True` 不再必然代表不能發送新指令。

因此主迴圈不應自行使用 `busy` 判斷是否允許重新決策，應改用 `runtime.can_send()`。

### 5.2 Command ID Matching

```python
runtime.execution.matches_command(cid)

runtime.execution.matches_retiring_command(cid)
```

以下方法目前仍需要由呼叫端先驗證事件是否屬於 Current Command：

- `on_action_started()`
- `on_action_ended()`
- `on_cantmove()`
- `on_notseeplayer()`

過期事件不得直接操作目前的 Runtime State。

### 5.3 Persistent Action API

```python
runtime.execution.is_persistent(action)

runtime.on_action_running(
    command_id=cid,
)

runtime.on_action_superseded(
    command_id=cid,
)
```

`on_action_running()` 回傳 Boolean，表示該 Heartbeat 是否被接受。

`on_action_superseded()` 回傳 `ExecutionResult | None`，用於結算被新 Command 取代的舊 Persistent Segment。

### 5.4 Attack Guard

```python
runtime.on_attack_start(
    "att1",
    command_id=cid,
)

runtime.on_attack_end(
    "att1",
    command_id=cid,
)
```

Attack Start / End 回傳 Boolean，表示事件是否被接受。

Attack Lock 現在與 Command ID 綁定，舊 Command 的 Attack End 不得解除新 Command 的 Attack Lock。

Attack End 可能晚於 Action End，因此不應使用 Current Execution Command ID 直接過濾 Attack End，而應交由 AttackGuard 驗證。

舊版不傳入 Command ID 的成對 Start / End 呼叫仍可使用，但新版整合應一致傳入 Command ID。

## 6. Persistent Movement

### 6.1 Movement Mapping

目前 Persistent Movement 僅套用於 Policy Source 的 Advance 與 PatrolStep。

Policy Action、Runtime Action 與 UE OSC Action 應保持分離。

以下為目前 IMPALA 的 Mapping：

| Policy Action | Runtime Action | UE OSC Action | Execution |
|---|---|---|---|
| Advance | Advance | advance_noatt | Persistent |
| PatrolStepLeft | PatrolStep | PatrolStep_noatt | Persistent |
| PatrolStepRight | PatrolStep | PatrolStep_noatt | Persistent |
| StrafeLeft | StrafeLeft | StrafeLeft | Atomic |
| StrafeRight | StrafeRight | StrafeRight | Atomic |
| SearchTurnLeft | SearchTurn | SearchTurn | Atomic |
| SearchTurnRight | SearchTurn | SearchTurn | Atomic |
| EvadeBack | EvadeBack | EvadeBack | Atomic |

PatrolStep 與 SearchTurn 的方向仍透過 value / angle 傳送。

A3C 應依照自己的 Action Space 與 Adapter 完成對應 Mapping，但 Runtime 所使用的 Persistent Action 名稱目前必須為 `Advance` 或 `PatrolStep`，且 Action Source 必須為 POLICY。

目前 `_noatt` Mapping 位於 IMPALA 的 `send_runtime_action()`，尚未整合至共用 Model Adapter，因此 A3C 需要自行接入對應的 OSC Mapping。

Recovery、Fallback、Hit Reaction 暫時維持 Atomic Execution。

注意：Fallback Advance 目前仍使用舊版 `Advance`，可能觸發 UE 自動攻擊。後續將配合 Explicit Attack Integration 調整。

### 6.2 Current / Retiring Command

新版 ExecutionController 同時維護：

| State | 用途 |
|---|---|
| `state` | 最新送出的 Command，可能尚未收到執行確認 |
| `retiring_state` | 已送出替代指令，但尚未收到結束確認的舊 Persistent Command |

Persistent Movement 收到有效的 `actrunning` 後，允許重新推論並發送下一個 Command。

送出新 Command 時，舊 Command 移入 `retiring_state`。

在 `retiring_state` 尚未完成結算前，不允許再發送第三個 Command。

正常切換範例：

```text
Send #18 advance_noatt
Receive #18 actstart
Receive #18 actrunning

Send #19 advance_noatt
Receive #18 act_abort
Finalize #18 as SUPERSEDED
Receive #19 actrunning

Send #20 ...
```

新 Command 的 `actstart` / `actrunning` 與舊 Command 的 `act_abort` 可能交換抵達順序，因此兩者應獨立處理。

相同 Persistent Movement 延續時，UE 不一定重新發送 `actstart`，因此新 Command 的第一個有效 `actrunning` 亦可作為執行確認。

### 6.3 Persistent Action Rejection

新 Command 被拒絕時，仍需分別處理新舊 Command。

```text
#18 Advance running
Send #19 StrafeRight

#18 act_abort
#19 notseeplayer

#18 -> SUPERSEDED
#19 -> REJECTED

Send Runtime Fallback
```

IMPALA 實機測試已確認上述情境可以正常執行。

### 6.4 Execution End Reasons

| Reason | Description |
|---|---|
| COMPLETED | 動作正常結束 |
| SUPERSEDED | Persistent Segment 被下一個 Command 正常取代 |
| INTERRUPTED | 非預期的動作中斷 |
| REJECTED | UE 拒絕執行動作 |
| START_TIMEOUT | 未收到執行開始確認 |
| END_TIMEOUT | 動作執行逾時或 Persistent Heartbeat 中斷 |

正常的 SUPERSEDED 不應被視為 Recovery Failure 或 Action Rejection。

目前 Runtime 在送出替代 Command 時，會先依 Persistent Segment 邊界處理原有 Recovery Verification，再註冊新動作。

### 6.5 Watchdog

| Watchdog | Default Timeout |
|---|---|
| Action Start | 1.0 sec |
| Atomic Action End | 5.0 sec |
| Persistent Heartbeat | 2.0 sec |
| Retiring Command Confirmation | 2.0 sec |

Persistent Movement 不受 Atomic Action 的固定總執行時間限制，而是依 Heartbeat 更新 Timeout。

若 Retiring Command 長時間未收到結束確認，目前會拋出 RuntimeError，避免繼續發送 Command 而造成執行狀態不一致。

Timeout 只代表 Python 未收到預期訊號，不代表 UE 已確實停止動作。

## 7. Event Handling Rules

| Event | Handling |
|---|---|
| actstart | 驗證 Current Command ID，呼叫 `on_action_started()` |
| actrunning | 呼叫 `on_action_running(cid)`，有效時允許重新決策 |
| actend | 若屬於 Retiring Command，結算為 SUPERSEDED；否則驗證 Current Command 後正常結束 |
| act_abort | 若屬於 Retiring Command，結算為 SUPERSEDED；若屬於 Current Command，呼叫 `on_action_aborted(cid)` |
| notseeplayer | 驗證 Current Command ID，執行 Rejection / Fallback |
| cantmove | 驗證 Current Command ID，通知 Recovery Controller |
| strafeleftfail | 目前主要用於 Diagnostics |
| att1start / att2start | 驗證並建立對應 Command ID 的 Attack Lock |
| att1end / att2end | 由 AttackGuard 驗證原本持有的 Command ID |
| enemy/status | 依 Command ID 歸屬至對應 Action Record |

Missing ID 或 Stale Event 不得直接套用至目前的 Runtime State。

同一批次內，應保留 Rejection 優先於一般 Action End 的處理語意。

Runtime Action 的優先順序維持：

```text
Stuck Recovery
    > Action Fallback
    > Hit Reaction
    > Policy Action
```

## 8. Main Loop & Transition Integration

A3C 主迴圈需配合 Persistent Execution Gate 調整。

建議處理流程：

```text
Receive Observation
    -> Consume Action Events
    -> Check Runtime Watchdog
    -> Update Perception / Combat Events
    -> Check Episode Terminal
    -> runtime.can_send()
    -> Check Runtime Pending Action
    -> Policy Inference
    -> Confirm Action Dispatch
    -> Rotate Previous Transition
    -> Send New Command
    -> Register Command ID
```

Action Event Queue 應在每次 Frame Poll 時處理，不應只在固定的 Policy Inference Stride 處理。

### 8.1 Transition Boundary

Persistent Action 的一次 `actrunning` 不代表上一個 Transition 必須結束。

只有確認要發送新的 Command 時，才應建立新的 Decision Boundary。

若本次推論沒有實際發送指令，應保留原本的 Policy Transition 與 Reward Accumulation。

目前 IMPALA 使用 Command Dispatch Boundary，而非 UE Abort ACK，作為 RL Transition 的切換點。

### 8.2 Runtime Actions

Recovery、Fallback、Hit Reaction 不應直接偽裝成 Policy 所選擇的 Action。

A3C 應依自身 Training Pipeline 處理 Runtime Override，避免將未由模型選擇的動作當成一般 Policy Sample。

UE 拒絕 Policy Action 時，也不應直接改寫該 Policy Action 為後續的 Runtime Fallback。

### 8.3 Terminal & Reset

Episode Finalization 前應先處理尚未消費的 Action Events，再結算剩餘 Transition 與 Terminal Reward。

Episode Reset / Reconnect 時應清除：

- Current / Retiring Execution State。
- Attack Guard。
- Recovery / Fallback / Hit Reaction State。
- Pending Action Event Queue。
- Episode-specific Observation、Transition 與 Reward State。

Command ID Counter 不應在 Episode Reset 或 Reconnect 時重新歸零。

## 9. IMPALA-specific Implementation

以下檔案屬於 IMPALA 整合層，A3C 可參考，但不需要直接複製其 Training Logic。

| File | Purpose |
|---|---|
| `stream_io.py` | OSC Sender / Receiver、Event Queue |
| `stream_infer.py` | Main Loop、Movement Mapping、Runtime Integration |
| `impala_event_coordinator.py` | ID-aware Event Consumption |
| `ground_truth_audit.py` | Command ID-based Ground Truth Attribution |
| `transition_tracker.py` | IMPALA Transition 與 Reward Attribution |
| `episode_finalizer.py` | Terminal Transition Finalization |

A3C 應依照自己的 Observation、Policy Inference、Training 與 Reward Pipeline 完成相同的 Runtime Integration。

## 10. Migration Checklist

### Required

- [ ] 同步更新共用 `runtime/` 模組。
- [ ] OSC Sender 新增 Command ID。
- [ ] OSC Receiver 解析 Command ID。
- [ ] 接收 `/actrunning` 與 `/actabort`。
- [ ] 建立 ID-aware Action Event Processing。
- [ ] Action / Attack Event 不再依賴舊 Boolean Pulse。
- [ ] Action Dispatch 時將 Command ID 傳入 Runtime。
- [ ] 使用 `runtime.can_send()` 控制重新決策。
- [ ] 正確處理 Attack Guard、Rejection、Recovery 與 Terminal Reset。

### Persistent Movement

- [ ] 啟用 `persistent_movement=True`。
- [ ] 確認 Runtime Action 與 `_noatt` OSC Mapping。
- [ ] 接入 Current / Retiring Command Handling。
- [ ] 允許有效 `actrunning` 觸發重新決策。
- [ ] 新舊 Command 分別結算。
- [ ] Transition 僅在實際 Dispatch 時切換。
- [ ] 隔離舊版與新版 Action Semantics 的訓練資料。

## 11. Known Limitations & Validation

### Known Limitations

- UE 部分 OSC Arguments 仍會累積歷史 Command ID。
- 相同 Persistent Movement 延續時，UE 不一定發送新的 Initial Status。
- 一般 enemy/status 尚未明確區分 Start / End。
- Damage Signal 尚未包含 Command ID，無法精確區分指令切換期間的傷害歸屬。
- Attack Start 過度延遲可能被視為 Stale Event。
- Persistent Movement 改變了原有 Action Dynamics，舊 Checkpoint 不保證維持原有表現。
- Explicit Attack Action 尚未接入 Policy Action Space。
- Recovery / Fallback 等 Runtime Actions 的 Reward Attribution 仍待調整。

### Validation

IMPALA 已通過既有 Regression Tests 與 Atomic / Persistent Movement 實機測試。

已確認：

- Command ID Tracking。
- Atomic Action Lifecycle。
- Persistent Advance Continuation。
- Persistent Movement 切換至 Atomic Action。
- Persistent Movement 切換至 Rejected Strafe。
- Fallback、Stuck Recovery、Hit Reaction。
- Episode Finalization、Rollout Flush、Reconnect。
- 實測 Ground Truth Diagnostics 均為 0。

PatrolStep 左右直接連續切換尚未完成實機驗證。

A3C 尚未完成新版 Runtime Migration 與實機驗收。