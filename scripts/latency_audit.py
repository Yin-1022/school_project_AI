# 啟用方式：
# 將 constant.py 中的 ENABLE_LATENCY_AUDIT 設為 True
#
# New-Item -ItemType Directory -Force logs/latency
# $env:PYTHONUNBUFFERED = "1"
# $stamp = Get-Date -Format "yyyyMMdd_HHmmss"                    
# $log = "logs/latency/runtime_actor_0_$stamp.log"
                          
# python -u scripts/stream_infer.py `
#     --actor-id actor_0 `
#     --frame-port 9999 `
#     --action-port 12345 `
#     --event-port 12346 > $log 2>&1

import json
from time import monotonic
from constant import ENABLE_LATENCY_AUDIT


def trace_latency(event, **fields):
    if not ENABLE_LATENCY_AUDIT:
        return

    record = {
        "event": event,
        "timestamp": monotonic(),
        **fields,
    }

    print("[LATENCY] " + json.dumps(record))