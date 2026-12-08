# Shared Runtime Migration Spec

本文件說明新版 Shared Runtime 與 UE OSC Protocol 的整合方式，以及 A3C 需要同步修改的內容。

目前 IMPALA 已完成 Command ID Tracking、ID-aware Event Processing、Persistent Movement、Transition Integration、Explicit Attack Integration 與 No-Attack Movement Mapping。

Reference Commit: 05695bf

## 1. Shared Runtime Changes

以下為需要同步更新的共用 Runtime 檔案。

| File | Changes |
|---|---|
| `runtime/types.py` | 新增 Command ID、Persistent Execution State、Execution End Reason |
| `runtime/execution.py` | Command ID Tracking、Persistent Execution Gate、Current / Retiring State、Heartbeat Watchdog，支援 Persistent Fallback Advance |
| `runtime/controller.py` | ID-aware Runtime API、Persistent Movement 設定、Action Abort / Superseded Handling、Explicit Attack Type Validation |
| `runtime/attack.py` | Attack Lock 與 Command ID 綁定 |
| `runtime/stuck_recovery.py` | Interrupted Action 的 Recovery Failure Handling |

原有 Recovery、Fallback、Hit Reaction 與 Model Adapter 架構維持不變，但 Fallback Advance 現在支援 Persistent Execution。

## 2. OSC Protocol

### 2.1 Action Command

新版 `/enemy/action` Payload 由兩個參數增加為三個：

```python
(action_name, float(value), command_id)
```

例如：

```python
("advance_noatt", 0.0, 18)
("attack1", 0.0, 19)
("StrafeLeft_noatt", 0.0, 20)
("attack2", 0.0, 21)
("PatrolStep_noatt", -50.0, 22)
("SearchTurn", 50.0, 23)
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

Explicit Attack Integration 與 Persistent Movement 為不同層級的功能。

若採用新版 No-Attack Movement Mapping，Model 必須具備自主選擇 Attack1 / Attack2 的能力，否則 Boss 將無法透過移動動作主動攻擊玩家。

IMPALA 已將 Action Space 由 10 維擴充至 12 維，A3C 應依照自身 Action Space 與 Observation Structure 進行對應調整，不需要直接沿用 IMPALA 的 Action ID 或 Tensor Dimension。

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

新版 RuntimeController 支援 Explicit Attack Type Validation：

| Runtime Action | Expected Attack Type |
|---|---|
| Attack1 | att1（Boss 普攻） |
| Attack2 | att2（Boss 技能1） |

當 Current Command 為 Attack1 / Attack2 時，`on_attack_start()` 會驗證 Attack Type 是否與 Runtime Action 相符。

有效的 Explicit Attack Start 亦可作為 Execution Start Confirmation。

新版 UE 的 Explicit Attack 同時具有 Action Lifecycle 與 Attack Lifecycle，兩者應分別處理：

| Event | Handling |
|---|---|
| actstart | 確認 Execution 開始 |
| att1start / att2start | 建立 Attack Lock |
| att1end / att2end | 解除 Attack Lock |
| actend | 正式結算 Execution |

Attack End 不應直接呼叫 `on_action_ended()`，否則可能在 UE 尚未結束 Action Lifecycle 時提前發送下一個 Command。

正常攻擊需在 Execution Gate 與 Attack Guard 均解除後，才允許重新發送指令。

主迴圈仍應統一透過 `runtime.can_send()` 判斷是否允許下一次 Action Dispatch。

攻擊未命中玩家不代表 Execution Failure，仍應依正常 Action / Attack End 訊號結算，並由 Reward System 評估攻擊成效。

## 6. Persistent Movement

### 6.1 Movement & Attack Mapping

新版戰鬥系統將 Movement 與 Attack 分離。

Movement Action 不再依賴 UE 自動觸發攻擊，Boss 必須透過 Policy 主動選擇 Attack1 / Attack2。

Policy Action、Runtime Action 與 UE OSC Action 應保持分離。

以下為目前 IMPALA 的 Mapping：

| Policy Action | Runtime Action | UE OSC Action | Execution |
|---|---|---|---|
| Advance | Advance | advance_noatt | Persistent |
| PatrolStepLeft | PatrolStep | PatrolStep_noatt | Persistent |
| PatrolStepRight | PatrolStep | PatrolStep_noatt | Persistent |
| StrafeLeft | StrafeLeft | StrafeLeft_noatt | Atomic |
| StrafeRight | StrafeRight | StrafeRight_noatt | Atomic |
| SearchTurnLeft | SearchTurn | SearchTurn | Atomic |
| SearchTurnRight | SearchTurn | SearchTurn | Atomic |
| EvadeBack | EvadeBack | EvadeBack | Atomic |
| Hold | Hold | Hold | Atomic |
| Attack1 | Attack1 | attack1 | Atomic |
| Attack2 | Attack2 | attack2 | Atomic |

PatrolStep 與 SearchTurn 的方向仍透過 value / angle 傳送。

目前 Persistent Execution 適用範圍：

| Action Source | Runtime Action |
|---|---|
| POLICY | Advance、PatrolStep |
| RUNTIME_FALLBACK | Advance |

其他 Runtime Actions 暫時維持 Atomic Execution。

Fallback Advance 同樣使用 `advance_noatt`，並在收到有效 `actrunning` 後允許重新決策。

Persistent Fallback 不代表該 Action 屬於 Policy Sample，其 Action Source 仍為 RUNTIME_FALLBACK。

目前 No-Attack Movement 與 Explicit Attack Mapping 位於 IMPALA 的 `send_runtime_action()`，尚未整合至共用 Model Adapter。

A3C 需要依照自身 Action Space 與 Adapter 實作對應 Mapping，並確保傳入 Shared Runtime 的 Action Name 符合其識別規則。

特別注意：

- Persistent Movement 使用 Runtime Action Name `Advance` 或 `PatrolStep`。
- Explicit Attack 使用 Runtime Action Name `Attack1` 或 `Attack2`。
- `_noatt` 與小寫 `attack1` / `attack2` 為實際送往 UE 的 OSC Action Name。
- 若 A3C Adapter 使用不同 Action Name，應先轉換為 Runtime 可識別的名稱。

`persistent_movement=False` 僅代表停用 Persistent Execution，並不會自動將 OSC Mapping 還原為舊版自動攻擊模式。

目前 Hold 的 Persistent Stop 行為已於 IMPALA 整合層接入，但尚未完成實機驗證。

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
Send #19 StrafeRight_noatt

Receive #18 act_abort
Receive #19 notseeplayer

#18 -> SUPERSEDED
#19 -> REJECTED

Send #20 advance_noatt (Runtime Fallback)
Receive #20 actstart
Receive #20 actrunning

Send #21 Next Policy Action
Receive #20 act_abort

#20 -> SUPERSEDED
```

新版 Runtime Fallback Advance 使用 Persistent Movement，不再透過舊版 Advance 自動觸發攻擊。

Fallback 收到有效 Heartbeat 後，即可依照原有 Runtime Priority 或 Policy 重新決策，不需要等待一般 actend。

原本被拒絕的 Policy Action 與後續 Runtime Fallback 必須分別處理，不應將兩者合併為同一個 Policy Action。

IMPALA 實機測試已確認上述完整流程可以正常執行。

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
| att1end / att2end | 由 AttackGuard 驗證原本持有的 Command ID |
| enemy/status | 依 Command ID 歸屬至對應 Action Record |
| att1start / att2start | 驗證 Current Command ID 與 Explicit Attack Type，建立 Attack Lock；有效 Explicit Attack Start 可確認 Execution 開始 |
| att1end / att2end | 由 AttackGuard 驗證原本持有的 Command ID 並解除 Attack Lock，不直接結算 Execution |

Missing ID 或 Stale Event 不得直接套用至目前的 Runtime State。

Explicit Attack 仍由 actend 正式結算 Execution，Attack End 僅負責解除 Attack Lock。

不應因為攻擊已結束，就忽略尚未收到 actend 的 Current Command。

Ground Truth Status 除了 Movement / Search Actions，也應支援 Attack1 / Attack2 的 Start / End Status，以供後續攻擊距離、可見性與戰鬥成效分析。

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

### 8.4 Explicit Attack & Action Space

採用 No-Attack Movement 後，Policy 必須能夠主動選擇 Attack1 / Attack2。

A3C 應依自身模型結構確認以下項目：

- Policy Action Space 與 Action ID Mapping。
- Model Policy Output Dimension。
- Observation 中與 Action Space 相關的 Feature Dimension。
- Action Mask、Cooldown 與 Action Postprocess。
- Training Sample 與 Checkpoint Compatibility。

Explicit Attack 應作為正常 Policy Action 參與模型決策、Transition 與 Reward Calculation，而非固定插入 Movement Action 後方。

IMPALA 目前在視覺系統判定玩家不可見時 Mask Attack1 / Attack2，但未使用 UE Ground Truth Distance 強制限制攻擊距離。

A3C 可依自身 Observation 與 Action Mask 設計調整，不需要直接複製 IMPALA 的限制條件。

由於 Movement 與 Attack Semantics 已改變，即使舊 Checkpoint 可以透過權重遷移載入，也不代表其原有戰鬥策略仍然有效。

新版訓練資料與舊版資料應分開管理。

### 8.5 Hold & Persistent Movement

Atomic Execution 下，Hold 可以代表暫時不發送新的 Action Command。

但 Persistent Movement 下，不發送 Command 代表原有 Movement 可能繼續執行，不能直接視為 Boss 已停止移動。

IMPALA 目前透過 `info["persistent_active"]` 判斷是否存在 Persistent Action。

若最終 Policy Action 為 Hold，且目前仍有 Persistent Movement，則產生新的 Hold Dispatch，嘗試停止舊 Movement。

此情境應依照正常 Current / Retiring Command Lifecycle 處理。

若沒有實際發送新 Command，則不應建立新的 Transition Boundary。

A3C 若具備 Hold 或其他停止移動的 Action，需區分 No Dispatch 與 Explicit Stop 兩種行為。

目前 IMPALA 的 Persistent → Hold 整合已實作，但 UE 停止行為與完整 Lifecycle 尚待實機確認。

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
| `constant.py` | Action Space、Observation Dimension、Checkpoint / Rollout Version |
| `observation_builder.py` | Action One-hot Encoding 與 Observation Expansion |
| `action_mask.py` | Explicit Attack Legality |
| `action_postprocess.py` | Policy Action Postprocess 與 Persistent Hold |
| `policy_inference.py` | 新版 Model Dimension 與 Checkpoint Version Validation |
| `migrate_explicit_attack_checkpoint.py` | 舊版 Actor-Critic Checkpoint 權重遷移 |
| `train_impala.py` | 新版 Learner Dimension 與 Rollout Compatibility Validation |
| `impala_learner.py` | 新版 Action Distribution Statistics |
| `episode_metrics.py` | Explicit Attack Episode Statistics |

A3C 應依照自己的 Observation、Policy Inference、Training 與 Reward Pipeline 完成相同的 Runtime Integration。

### 9.1 IMPALA Model & Data Migration

目前 IMPALA 使用 `explicit_attack_v1` Action Space Version。

| Item | Previous | Current |
|---|---|---|
| Policy Action Dimension | 10 | 12 |
| Extra Observation Dimension | 24 | 26 |
| Attack1 Action ID | N/A | 10 |
| Attack2 Action ID | N/A | 11 |

原有 Action ID 0–9 保持不變。

Checkpoint Migration 保留 Visual Encoder、Shared Trunk 與原有 Policy Weights，並重新對應 Extra Encoder 中的 Action One-hot Features。

新增 Attack Output 由舊 Advance Policy Weight 初始化；Value Head 與 Optimizer State 重新初始化，Training Step 從 0 開始。

新版 Checkpoint 與 Rollout 使用獨立路徑，避免與舊版 Action Semantics 的資料混用。

上述 Dimension、Action ID 與 Weight Migration Strategy 均為 IMPALA-specific Implementation，A3C 不需要直接沿用。

### 9.2 Ground Truth Continuation Proxy

相同 Persistent Action 延續時，UE 不一定重新發送 Initial Status。

IMPALA 透過 Command ID 記錄 Continuation Relationship，並在 Episode Finalization 時，使用上一個相同 Persistent Segment 的 Abort Status 作為下一個 Segment 的 Initial Status Proxy。

Proxy 僅在缺少實際 Initial Status、上一個 Segment 正常結算且 Runtime Action 相同時使用。

實際 GT Status 與 Proxy Status 分開儲存及統計，不將 Proxy 視為真實測量值，也不直接用於 Reward Calculation 或 Perception Accuracy。

目前 Coverage Summary 包含：

- Measured：具有實際起訖距離的完成動作。
- Proxy：使用 Continuation Proxy 補足起始距離的完成動作。
- Missing：缺少完整距離資訊的完成動作。

A3C 若需要 Persistent Movement Performance Evaluation，可參考此設計，但不必直接複製 IMPALA 的 Ground Truth Audit。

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
- [ ] Fallback Advance 使用 `advance_noatt` 並支援 Persistent Execution。
- [ ] Persistent Fallback 收到 Heartbeat 後可正常恢復 Policy Decision。
- [ ] 區分 Persistent Movement 下的 No Dispatch 與 Explicit Hold。

### Explicit Attack

- [ ] Policy Action Space 支援 Attack1 / Attack2。
- [ ] 同步更新 Model Output 與相關 Observation Dimension。
- [ ] 更新 Action Mask、Postprocess 與 Action ID Mapping。
- [ ] Movement 使用對應的 No-Attack OSC Action。
- [ ] Attack1 / Attack2 對應 `attack1` / `attack2`。
- [ ] 驗證 Explicit Attack Type 與 Command ID。
- [ ] Attack End 僅解除 Attack Lock，由 actend 結算 Execution。
- [ ] 驗證 Persistent Movement → Attack、Attack → Movement、Attack → Attack。
- [ ] 攻擊未命中時仍可正常結束 Execution。
- [ ] 隔離不相容的 Checkpoint 與 Training Samples。
- [ ] 驗證 Episode Terminal 與 Model Training Pipeline。

## 11. Known Limitations & Validation

### Known Limitations

- UE 部分 OSC Arguments 仍會累積歷史 Command ID。
- 相同 Persistent Movement 延續時，UE 不一定發送新的 Initial Status，目前 IMPALA 使用獨立的 Continuation Proxy 補足部分 Audit 資訊。
- 一般 enemy/status 尚未明確區分 Start / End。
- Damage Signal 尚未包含 Command ID，無法精確區分指令切換期間的傷害歸屬。
- Attack Start 過度延遲可能被視為 Stale Event。
- Persistent Movement 與 Explicit Attack 改變了原有 Action Dynamics，舊 Checkpoint 不保證維持原有表現。
- EvadeBack 曾發生 Atomic Action End Timeout，實際動作時長與 UE 訊號延遲仍待確認。
- Persistent Movement → Hold 尚未完成實機驗證。
- PatrolStep 左右直接連續切換尚未完成實機驗證。
- Recovery / Fallback 等 Runtime Actions 的 Reward Attribution 仍待調整。
- Attack Timing、Attack Efficiency、Evasion Strategy 與 Reward Design 尚待進一步評估。

### Validation

IMPALA 已通過既有 Regression Tests，並完成 Atomic / Persistent Movement、Explicit Attack 與 Learner Smoke Test。

已確認：

- Command ID Tracking。
- Atomic Action Lifecycle。
- Persistent Advance Continuation。
- Persistent Movement 切換至 Atomic Action。
- Persistent Movement 切換至 Rejected Strafe。
- Rejected Strafe → Persistent Fallback → Policy Action。
- PatrolStepLeft / PatrolStepRight 與 SearchTurn 切換。
- Stuck Recovery 與 Hit Reaction。
- No-Attack Movement Mapping。
- Attack1 / Attack2 對應 UE 普攻與技能1。
- Action Execution 與 Attack Lock 分別結算。
- Persistent Movement → Attack。
- Attack → Movement / Attack。
- 未命中攻擊仍正常結束。
- Episode Finalization、Rollout Flush、Reconnect。
- Ground Truth Attack Status 與 Continuation Proxy。
- 最新完整 Episode 的四項 Ground Truth Diagnostics 均為 0。

IMPALA Model Integration 已確認：

- Action Space 10 → 12。
- Extra Observation 24 → 26。
- Checkpoint Migration。
- Rollout Version Isolation。
- Learner 成功載入兩個 Unroll、共 40 個 Valid Steps，完成一次參數更新。
- Policy Loss、Value Loss、Entropy、Importance Ratio 與 Gradient Norm 均正常，未觀察到 NaN / Inf。

目前 Learner Smoke Test 尚未涵蓋 Terminal Batch Update 與新版 Checkpoint Hot Reload 實機驗證。

上述測試以系統整合與資料流程驗證為主，不代表新版 Policy 已具備穩定戰鬥能力或完成正式訓練。

A3C 尚未完成新版 Runtime Migration 與實機驗收。