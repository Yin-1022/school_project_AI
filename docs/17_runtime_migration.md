17-A-1 — cf476f8
通訊協議變更
項目	變更
/enemy/action	Payload 由 2 個參數增加為 3 個
send_action()	現在回傳 Command ID
OSC Receiver	新增 Command ID 解析
Action Events	新增事件佇列
/actrunning	新增接收
/act_abort	新增接收

A3C 若使用自己的 OSC 通訊模組，就需要同步支援新版協議。

17-A-2-1 — 7142926
共用 Runtime 變更
檔案	變更內容
runtime/types.py	ExecutionState 新增 command_id
runtime/types.py	ExecutionResult 新增 command_id
runtime/execution.py	on_action_sent() 新增選填參數
runtime/execution.py	新增 matches_command()
runtime/execution.py	Completion、Timeout、Rejection 保留 Command ID
runtime/controller.py	on_action_sent() 支援傳入 Command ID

## 17-A-2 — Command Lifecycle & Event Attribution

Commits: `a5992d2`, `6ae61fd`

### Shared Runtime Changes

| File | Changes |
|---|---|
| `runtime/types.py` | 新增 `ExecutionEndReason.INTERRUPTED` |
| `runtime/execution.py` | `abort()` 支援 `REJECTED` 與 `INTERRUPTED`，ExecutionResult 保留 Command ID |
| `runtime/controller.py` | Attack Start / End 支援 Command ID，新增 `on_action_aborted()` |
| `runtime/attack.py` | Attack Lock 與 Command ID 綁定，Timeout / Reset 同步清除 ID |
| `runtime/stuck_recovery.py` | Interrupted Action 納入 Recovery Failure Handling |

### Runtime API

```python
runtime.on_action_sent(action, command_id=cid)

runtime.execution.matches_command(cid)

runtime.on_action_started()
runtime.on_action_ended()

runtime.on_action_aborted(command_id=cid)

runtime.on_attack_start("att1", command_id=cid)
runtime.on_attack_end("att1", command_id=cid)
```

`on_action_started()`、`on_action_ended()`、`on_notseeplayer()` 及 `on_cantmove()` 目前仍需要由呼叫端先驗證 Command ID。

Attack End 則由 AttackGuard 驗證其持有的 Command ID，不應單純使用目前的 Execution Command ID 過濾，因為 Attack End 可能晚於 Action End。

Attack Start / End 現在回傳 `bool`，表示事件是否被接受。

### OSC Event Processing

新版 `stream_io.py` 不再透過 OSC Callback 直接更新 Action / Attack Boolean Pulse，而是將事件放入 `action_events` Queue，由 Runtime 主執行緒處理。

ActionEvent 格式：

```python
@dataclass(frozen=True)
class ActionEvent:
    event_type: str
    command_id: int | None
    payload: tuple
    received_at: float
```

包含以下事件：

- actstart / actend
- actrunning / act_abort
- att1start / att1end
- att2start / att2end
- enemy/status
- cantmove / strafeleftfail / notseeplayer

A3C 若使用自己的 OSC Receiver，必須自行實作對應的 ID-aware Event Processing。

若使用新版共用 `stream_io.py`，則必須改為消費 Event Queue，不能繼續依賴舊 Boolean Pulse。

### Event Handling Rules

1. 過期 Command 的 actend 不得解除目前 Action Lock。
2. 過期 Command 的 notseeplayer 不得觸發目前 Action 的 Fallback。
3. Attack End 必須與 Attack Start 的 Command ID 一致。
4. Episode Reset 清除 Runtime State 與 Event Queue，但不重置 Command ID Counter。
5. Terminal Finalization 前應先消費尚未處理的 Action Events。
6. 缺少 Command ID 的 Action Event 不應直接套用至目前 Command。
7. Health / Damage / Game Result 等全域訊號暫時維持原有協議。

### A3C Adapter Compatibility

目前 `A3CAdapter.to_osc_payload()` 仍回傳 `(action_name, value)`。

Command ID 應由 OSC Sender 在實際傳送時附加，最終送出的 Payload 為：

```python
(action_name, float(value), command_id)
```

舊版 Runtime API 仍允許不傳入 Command ID，但這不代表舊版 OSC Protocol 與新版 UE 可以直接相容。

### IMPALA-specific Changes

以下修改屬於 IMPALA 整合層，A3C 不需要直接複製：

- `impala_event_coordinator.py`：Action Event Queue Consumption。
- `ground_truth_audit.py`：依 Command ID 配對 Ground Truth。
- `transition_tracker.py`：Rejected Transition 與 Combat Attribution。
- `stream_infer.py`：Runtime Event Processing 與 Terminal Integration。

A3C 可參考上述實作，但應依照自身 Training / Transition Pipeline 整合。

### Known Limitations

- UE 部分 OSC 訊號仍會累積歷史 Arguments，目前取最後一個正整數作為 Command ID。
- 一般 enemy/status 尚未區分 Start / End，無法完全處理同一 Command 內的 Status 亂序。
- Persistent Movement 尚未啟用，actrunning 與 act_abort 的正式切換機制留待 17-A-3。
- Attack Start 過度延遲可能被判定為 Stale Event。

### Validation

IMPALA 已通過既有 Regression Tests 與 Atomic Action Runtime Smoke Test，確認正常動作、攻擊、拒絕、Fallback、Stuck Recovery、Episode Finalization 與 Reconnect。

實機測試中，Ground Truth Audit 的四項 Diagnostics 均為 0。

A3C 尚未完成新版協議整合與實機驗收。