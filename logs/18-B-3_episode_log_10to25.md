========== Episode 1 Summary ==========
Actor actor_0 | Policy Step: 10 |  Map: castle | 
Result: Boss Loss | Steps: 40 | Duration: 251.94 sec | 
Selected Return: -7.00 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -1.40 | 

Actions:
  Advance: 12
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 5
  SearchTurnLeft: 0
  SearchTurnRight: 3
  EvadeBack: 5
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 5
  Attack2: 9
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 40.00 | 
    Player -> Boss: 460.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 40.00 | 
  Raw Damage:
    Boss -> Player: 40.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.4000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.6000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=30
    TP=22 | TN=2 | FP=4 | FN=2
    Accuracy=80.00% | Precision=84.62% | Recall=91.67%
    Specificity=33.33% | F1=88.00%
  Movement: N=12
    TP=12 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=4
    TP=0 | TN=2 | FP=0 | FN=2
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=14
    TP=10 | TN=0 | FP=4 | FN=0
    Accuracy=71.43% | Precision=71.43% | Recall=100.00%
    Specificity=0.00% | F1=83.33%

Movement:
  Advance:
    Attempts: 12 | Completed: 12 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 5 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: +16.01
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 5 | Completed: 4 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 2 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +56.31

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 1 | Failed: 1
    Maintained: 1 | Lost: 0
    Reacquire Rate: 50.00%
    Mean Start Distance: 450.68
    Mean End Distance: 400.60
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 367.60
    Mean End Distance: 243.74

Ground Truth Coverage:
  Advance: Measured=8 | Proxy=4 | Missing=0 | Completed=12 | Proxy Mean ΔDistance=-152.38
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0
========== Combat Evaluation ==========
Attack1:
  Attempts: 5 | Completed: 5 | Interrupted: 0
  Attribution Coverage: 5/5
  Hit Actions: 0 | Miss Actions: 5 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 40.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 286.80 | N=5
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 286.80
  Mean Duration: 1.92 sec | N=5
  Abort Reasons: None
Attack2:
  Attempts: 9 | Completed: 9 | Interrupted: 0
  Attribution Coverage: 9/9
  Hit Actions: 2 | Miss Actions: 7 | Attributed Hit Rate: 22.22%
  Damage Dealt: 40.00 | Damage Taken: 180.00
  Damage per Matched Attempt: 4.44
  Mean Start Distance: 254.48 | N=9
  Mean Hit Start Distance: 235.99
  Mean Miss Start Distance: 259.76
  Mean Duration: 2.49 sec | N=9
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 40
Overrides: 0
Override Rate: 0.00%
Dispatches: 40
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 12
  Attack2: 9
  Attack1: 5
  EvadeBack: 5
  StrafeRight: 5
  SearchTurnRight: 3
  PatrolStepRight: 1

Override Counts:
========================================

========== Episode 2 Summary ==========
Actor actor_0 | Policy Step: 11 |  Map: castle | 
Result: Boss Loss | Steps: 42 | Duration: 86.16 sec | 
Selected Return: -6.83 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -1.23 | 

Actions:
  Advance: 10
  Hold: 0
  StrafeLeft: 3
  StrafeRight: 6
  SearchTurnLeft: 5
  SearchTurnRight: 2
  EvadeBack: 5
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 2
  Attack2: 9
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 24 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 1 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 40.00 | 
    Player -> Boss: 480.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 20.00 | 
  Raw Damage:
    Boss -> Player: 40.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.4000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.6000 | 
========== Ground Truth Audit ==========
Perception:
  Overall: N=28
    TP=20 | TN=3 | FP=1 | FN=4
    Accuracy=82.14% | Precision=95.24% | Recall=83.33%
    Specificity=75.00% | F1=88.89%
  Movement: N=10
    TP=10 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=7
    TP=0 | TN=3 | FP=0 | FN=4
    Accuracy=42.86% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=11
    TP=10 | TN=0 | FP=1 | FN=0
    Accuracy=90.91% | Precision=90.91% | Recall=100.00%
    Specificity=0.00% | F1=95.24%

Movement:
  Advance:
    Attempts: 10 | Completed: 10 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +34.14
  StrafeLeft:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: -131.51
  StrafeRight:
    Attempts: 6 | Completed: 5 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 4 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +117.33

Search:
  SearchTurnLeft:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Reacquired: 0 | Failed: 2
    Maintained: 1 | Lost: 2
    Reacquire Rate: 0.00%
    Mean Start Distance: 375.24
    Mean End Distance: 211.46
  SearchTurnRight:
    Attempts: 2 | Completed: 1 | Aborted: 1
    Reacquired: 1 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 100.00%
    Mean Start Distance: 318.96
    Mean End Distance: 124.98
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00

Ground Truth Coverage:
  Advance: Measured=2 | Proxy=7 | Missing=1 | Completed=10 | Proxy Mean ΔDistance=+7.45
  SearchTurnLeft: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0
========== Combat Evaluation ==========
Attack1:
  Attempts: 2 | Completed: 2 | Interrupted: 0
  Attribution Coverage: 2/2
  Hit Actions: 0 | Miss Actions: 2 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 0.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 349.64 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 349.64
  Mean Duration: 1.93 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 9 | Completed: 9 | Interrupted: 0
  Attribution Coverage: 9/9
  Hit Actions: 2 | Miss Actions: 7 | Attributed Hit Rate: 22.22%
  Damage Dealt: 40.00 | Damage Taken: 180.00
  Damage per Matched Attempt: 4.44
  Mean Start Distance: 279.94 | N=9
  Mean Hit Start Distance: 104.21
  Mean Miss Start Distance: 330.14
  Mean Duration: 2.50 sec | N=9
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 42
Overrides: 0
Override Rate: 0.00%
Dispatches: 42
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 10
  Attack2: 9
  StrafeRight: 6
  SearchTurnLeft: 5
  EvadeBack: 5
  StrafeLeft: 3
  SearchTurnRight: 2
  Attack1: 2

Override Counts:
========================================

========== Episode 3 Summary ==========
Actor actor_0 | Policy Step: 12 |  Map: castle | 
Result: Boss Loss | Steps: 48 | Duration: 94.27 sec | 
Selected Return: -7.14 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -1.34 | 

Actions:
  Advance: 16
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 8
  SearchTurnLeft: 0
  SearchTurnRight: 5
  EvadeBack: 4
  PatrolRight: 3
  PatrolLeft: 0
  Attack1: 2
  Attack2: 9
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 20.00 | 
    Player -> Boss: 460.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 40.00 | 
  Raw Damage:
    Boss -> Player: 20.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.2000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.8000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=32
    TP=19 | TN=3 | FP=5 | FN=5
    Accuracy=68.75% | Precision=79.17% | Recall=79.17%
    Specificity=37.50% | F1=79.17%
  Movement: N=13
    TP=13 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=8
    TP=0 | TN=3 | FP=0 | FN=5
    Accuracy=37.50% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=11
    TP=6 | TN=0 | FP=5 | FN=0
    Accuracy=54.55% | Precision=54.55% | Recall=100.00%
    Specificity=0.00% | F1=70.59%

Movement:
  Advance:
    Attempts: 16 | Completed: 15 | Aborted: 1
    Abort Reasons: episode_terminal=1
    Failure Signals: None
    Closer: 1 | Farther: 5 | Unchanged: 0
    Mean ΔDistance: -21.61
  StrafeLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +203.71
  StrafeRight:
    Attempts: 8 | Completed: 6 | Aborted: 2
    Abort Reasons: notseeplayer_rejected=2
    Failure Signals: None
    Closer: 4 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +63.28

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Reacquired: 1 | Failed: 1
    Maintained: 3 | Lost: 0
    Reacquire Rate: 50.00%
    Mean Start Distance: 325.20
    Mean End Distance: 307.40
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 2 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 308.85
    Mean End Distance: 287.86

Ground Truth Coverage:
  Advance: Measured=6 | Proxy=8 | Missing=1 | Completed=15 | Proxy Mean ΔDistance=-23.93
  PatrolStepRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=6 | Proxy=0 | Missing=0 | Completed=6 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 2 | Completed: 2 | Interrupted: 0
  Attribution Coverage: 2/2
  Hit Actions: 0 | Miss Actions: 2 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 0.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 326.55 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 326.55
  Mean Duration: 1.93 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 9 | Completed: 9 | Interrupted: 0
  Attribution Coverage: 9/9
  Hit Actions: 1 | Miss Actions: 8 | Attributed Hit Rate: 11.11%
  Damage Dealt: 20.00 | Damage Taken: 180.00
  Damage per Matched Attempt: 2.22
  Mean Start Distance: 270.07 | N=9
  Mean Hit Start Distance: 324.49
  Mean Miss Start Distance: 263.27
  Mean Duration: 2.49 sec | N=9
  Abort Reasons: None

========== Policy Evaluation ==========
Proposals: 48
Overrides: 0
Override Rate: 0.00%
Dispatches: 48
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 16
  Attack2: 9
  StrafeRight: 8
  SearchTurnRight: 5
  EvadeBack: 4
  PatrolStepRight: 3
  Attack1: 2
  StrafeLeft: 1

Override Counts:
========================================

========== Episode 4 Summary ==========
Actor actor_0 | Policy Step: 12 |  Map: castle | 
Result: Boss Loss | Steps: 48 | Duration: 94.27 sec | 
Selected Return: -7.14 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -1.34 | 

Actions:
  Advance: 16
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 8
  SearchTurnLeft: 0
  SearchTurnRight: 5
  EvadeBack: 4
  PatrolRight: 3
  PatrolLeft: 0
  Attack1: 2
  Attack2: 9
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 20.00 | 
    Player -> Boss: 460.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 40.00 | 
  Raw Damage:
    Boss -> Player: 20.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.2000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.8000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=32
    TP=19 | TN=3 | FP=5 | FN=5
    Accuracy=68.75% | Precision=79.17% | Recall=79.17%
    Specificity=37.50% | F1=79.17%
  Movement: N=13
    TP=13 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=8
    TP=0 | TN=3 | FP=0 | FN=5
    Accuracy=37.50% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=11
    TP=6 | TN=0 | FP=5 | FN=0
    Accuracy=54.55% | Precision=54.55% | Recall=100.00%
    Specificity=0.00% | F1=70.59%

Movement:
  Advance:
    Attempts: 16 | Completed: 15 | Aborted: 1
    Abort Reasons: episode_terminal=1
    Failure Signals: None
    Closer: 1 | Farther: 5 | Unchanged: 0
    Mean ΔDistance: -21.61
  StrafeLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +203.71
  StrafeRight:
    Attempts: 8 | Completed: 6 | Aborted: 2
    Abort Reasons: notseeplayer_rejected=2
    Failure Signals: None
    Closer: 4 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +63.28

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Reacquired: 1 | Failed: 1
    Maintained: 3 | Lost: 0
    Reacquire Rate: 50.00%
    Mean Start Distance: 325.20
    Mean End Distance: 307.40
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 2 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 308.85
    Mean End Distance: 287.86

Ground Truth Coverage:
  Advance: Measured=6 | Proxy=8 | Missing=1 | Completed=15 | Proxy Mean ΔDistance=-23.93
  PatrolStepRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=6 | Proxy=0 | Missing=0 | Completed=6 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 2 | Completed: 2 | Interrupted: 0
  Attribution Coverage: 2/2
  Hit Actions: 0 | Miss Actions: 2 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 0.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 326.55 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 326.55
  Mean Duration: 1.93 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 9 | Completed: 9 | Interrupted: 0
  Attribution Coverage: 9/9
  Hit Actions: 1 | Miss Actions: 8 | Attributed Hit Rate: 11.11%
  Damage Dealt: 20.00 | Damage Taken: 180.00
  Damage per Matched Attempt: 2.22
  Mean Start Distance: 270.07 | N=9
  Mean Hit Start Distance: 324.49
  Mean Miss Start Distance: 263.27
  Mean Duration: 2.49 sec | N=9
  Abort Reasons: None

========== Policy Evaluation ==========
Proposals: 48
Overrides: 0
Override Rate: 0.00%
Dispatches: 48
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 16
  Attack2: 9
  StrafeRight: 8
  SearchTurnRight: 5
  EvadeBack: 4
  PatrolStepRight: 3
  Attack1: 2
  StrafeLeft: 1

Override Counts:
========================================

========== Episode 5 Summary ==========
Actor actor_0 | Policy Step: 13 |  Map: castle | 
Result: Boss Loss | Steps: 51 | Duration: 89.14 sec | 
Selected Return: -6.49 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -0.89 | 

Actions:
  Advance: 18
  Hold: 0
  StrafeLeft: 3
  StrafeRight: 9
  SearchTurnLeft: 0
  SearchTurnRight: 7
  EvadeBack: 4
  PatrolRight: 3
  PatrolLeft: 1
  Attack1: 0
  Attack2: 6
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 22 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 3 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 40.00 | 
    Player -> Boss: 440.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 60.00 | 
  Raw Damage:
    Boss -> Player: 40.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.4000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.6000 | 
========== Ground Truth Audit ==========
Perception:
  Overall: N=30
    TP=18 | TN=9 | FP=1 | FN=2
    Accuracy=90.00% | Precision=94.74% | Recall=90.00%
    Specificity=90.00% | F1=92.31%
  Movement: N=13
    TP=13 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=11
    TP=0 | TN=9 | FP=0 | FN=2
    Accuracy=81.82% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=6
    TP=5 | TN=0 | FP=1 | FN=0
    Accuracy=83.33% | Precision=83.33% | Recall=100.00%
    Specificity=0.00% | F1=90.91%

Movement:
  Advance:
    Attempts: 18 | Completed: 18 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: -9.64
  StrafeLeft:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +238.65
  StrafeRight:
    Attempts: 9 | Completed: 5 | Aborted: 4
    Abort Reasons: notseeplayer_rejected=4
    Failure Signals: None
    Closer: 3 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: -10.98

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 7 | Completed: 7 | Aborted: 0
    Reacquired: 2 | Failed: 4
    Maintained: 1 | Lost: 0
    Reacquire Rate: 33.33%
    Mean Start Distance: 283.96
    Mean End Distance: 189.99
  PatrolStepLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 152.66
    Mean End Distance: 217.01
  PatrolStepRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 0 | Failed: 2
    Maintained: 0 | Lost: 1
    Reacquire Rate: 0.00%
    Mean Start Distance: 233.26
    Mean End Distance: 158.17

Ground Truth Coverage:
  Advance: Measured=5 | Proxy=10 | Missing=3 | Completed=18 | Proxy Mean ΔDistance=-9.04
  PatrolStepLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  PatrolStepRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=7 | Proxy=0 | Missing=0 | Completed=7 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0
========== Combat Evaluation ==========
Attack1:
  Attempts: 0 | Completed: 0 | Interrupted: 0
  Attribution Coverage: 0/0
  Hit Actions: 0 | Miss Actions: 0 | Attributed Hit Rate: N/A
  Damage Dealt: 0.00 | Damage Taken: 0.00
  Damage per Matched Attempt: N/A
  Mean Start Distance: N/A | N=0
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: N/A
  Mean Duration: N/A | N=0
  Abort Reasons: None
Attack2:
  Attempts: 6 | Completed: 5 | Interrupted: 1
  Attribution Coverage: 6/6
  Hit Actions: 2 | Miss Actions: 3 | Attributed Hit Rate: 40.00%
  Damage Dealt: 40.00 | Damage Taken: 120.00
  Damage per Matched Attempt: 6.67
  Mean Start Distance: 229.86 | N=6
  Mean Hit Start Distance: 184.48
  Mean Miss Start Distance: 260.52
  Mean Duration: 2.49 sec | N=5
  Abort Reasons: {'episode_terminal': 1}
========== Policy Evaluation ==========
Proposals: 51
Overrides: 0
Override Rate: 0.00%
Dispatches: 51
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 18
  StrafeRight: 9
  SearchTurnRight: 7
  Attack2: 6
  EvadeBack: 4
  StrafeLeft: 3
  PatrolStepRight: 3
  PatrolStepLeft: 1

Override Counts:
========================================

========== Episode 6 Summary ==========
Actor actor_0 | Policy Step: 14 |  Map: castle | 
Result: Boss Loss | Steps: 51 | Duration: 100.56 sec | 
Selected Return: -7.06 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -1.26 | 

Actions:
  Advance: 12
  Hold: 0
  StrafeLeft: 3
  StrafeRight: 13
  SearchTurnLeft: 3
  SearchTurnRight: 4
  EvadeBack: 3
  PatrolRight: 3
  PatrolLeft: 0
  Attack1: 1
  Attack2: 9
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 24 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 1 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 20.00 | 
    Player -> Boss: 480.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 20.00 | 
  Raw Damage:
    Boss -> Player: 20.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.2000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.8000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=37
    TP=23 | TN=6 | FP=4 | FN=4
    Accuracy=78.38% | Precision=85.19% | Recall=85.19%
    Specificity=60.00% | F1=85.19%
  Movement: N=17
    TP=17 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=10
    TP=0 | TN=6 | FP=0 | FN=4
    Accuracy=60.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=10
    TP=6 | TN=0 | FP=4 | FN=0
    Accuracy=60.00% | Precision=60.00% | Recall=100.00%
    Specificity=0.00% | F1=75.00%

Movement:
  Advance:
    Attempts: 12 | Completed: 12 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +54.00
  StrafeLeft:
    Attempts: 3 | Completed: 2 | Aborted: 1
    Abort Reasons: episode_terminal=1
    Failure Signals: None
    Closer: 0 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: -36.58
  StrafeRight:
    Attempts: 13 | Completed: 11 | Aborted: 2
    Abort Reasons: notseeplayer_rejected=2
    Failure Signals: None
    Closer: 7 | Farther: 4 | Unchanged: 0
    Mean ΔDistance: +117.97

Search:
  SearchTurnLeft:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 1 | Failed: 2
    Maintained: 0 | Lost: 0
    Reacquire Rate: 33.33%
    Mean Start Distance: 157.04
    Mean End Distance: 131.22
  SearchTurnRight:
    Attempts: 4 | Completed: 4 | Aborted: 0
    Reacquired: 1 | Failed: 1
    Maintained: 1 | Lost: 1
    Reacquire Rate: 50.00%
    Mean Start Distance: 549.93
    Mean End Distance: 286.26
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 2 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 195.57
    Mean End Distance: 122.03

Ground Truth Coverage:
  Advance: Measured=4 | Proxy=7 | Missing=1 | Completed=12 | Proxy Mean ΔDistance=+6.06
  PatrolStepRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=11 | Proxy=0 | Missing=0 | Completed=11 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 1 | Completed: 1 | Interrupted: 0
  Attribution Coverage: 1/1
  Hit Actions: 0 | Miss Actions: 1 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 0.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 208.68 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 208.68
  Mean Duration: 1.92 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 9 | Completed: 9 | Interrupted: 0
  Attribution Coverage: 9/9
  Hit Actions: 1 | Miss Actions: 8 | Attributed Hit Rate: 11.11%
  Damage Dealt: 20.00 | Damage Taken: 160.00
  Damage per Matched Attempt: 2.22
  Mean Start Distance: 204.33 | N=9
  Mean Hit Start Distance: 251.50
  Mean Miss Start Distance: 198.44
  Mean Duration: 2.49 sec | N=9
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 51
Overrides: 0
Override Rate: 0.00%
Dispatches: 51
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  StrafeRight: 13
  Advance: 12
  Attack2: 9
  SearchTurnRight: 4
  EvadeBack: 3
  PatrolStepRight: 3
  StrafeLeft: 3
  SearchTurnLeft: 3
  Attack1: 1

Override Counts:
========================================

========== Episode 7 Summary ==========
Actor actor_0 | Policy Step: 15 |  Map: castle | 
Result: Boss Loss | Steps: 43 | Duration: 91.58 sec | 
Selected Return: -7.14 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -1.54 | 

Actions:
  Advance: 10
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 7
  SearchTurnLeft: 1
  SearchTurnRight: 0
  EvadeBack: 4
  PatrolRight: 3
  PatrolLeft: 0
  Attack1: 6
  Attack2: 11
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 25 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 0 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 40.00 | 
    Player -> Boss: 500.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 0.00 | 
  Raw Damage:
    Boss -> Player: 40.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.4000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.6000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=35
    TP=29 | TN=1 | FP=2 | FN=3
    Accuracy=85.71% | Precision=93.55% | Recall=90.62%
    Specificity=33.33% | F1=92.06%
  Movement: N=14
    TP=14 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=4
    TP=0 | TN=1 | FP=0 | FN=3
    Accuracy=25.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=17
    TP=15 | TN=0 | FP=2 | FN=0
    Accuracy=88.24% | Precision=88.24% | Recall=100.00%
    Specificity=0.00% | F1=93.75%

Movement:
  Advance:
    Attempts: 10 | Completed: 10 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 4 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +139.19
  StrafeLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +164.36
  StrafeRight:
    Attempts: 7 | Completed: 7 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 6 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +144.17

Search:
  SearchTurnLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 177.54
    Mean End Distance: 303.25
  SearchTurnRight:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 2 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 395.77
    Mean End Distance: 303.15

Ground Truth Coverage:
  Advance: Measured=6 | Proxy=4 | Missing=0 | Completed=10 | Proxy Mean ΔDistance=-90.47
  PatrolStepRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=7 | Proxy=0 | Missing=0 | Completed=7 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 6 | Completed: 6 | Interrupted: 0
  Attribution Coverage: 6/6
  Hit Actions: 1 | Miss Actions: 5 | Attributed Hit Rate: 16.67%
  Damage Dealt: 20.00 | Damage Taken: 40.00
  Damage per Matched Attempt: 3.33
  Mean Start Distance: 266.52 | N=6
  Mean Hit Start Distance: 112.52
  Mean Miss Start Distance: 297.32
  Mean Duration: 1.94 sec | N=6
  Abort Reasons: None
Attack2:
  Attempts: 11 | Completed: 10 | Interrupted: 1
  Attribution Coverage: 11/11
  Hit Actions: 1 | Miss Actions: 9 | Attributed Hit Rate: 10.00%
  Damage Dealt: 20.00 | Damage Taken: 260.00
  Damage per Matched Attempt: 1.82
  Mean Start Distance: 233.23 | N=11
  Mean Hit Start Distance: 182.66
  Mean Miss Start Distance: 235.02
  Mean Duration: 2.49 sec | N=10
  Abort Reasons: {'episode_terminal': 1}
========== Policy Evaluation ==========
Proposals: 43
Overrides: 0
Override Rate: 0.00%
Dispatches: 43
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 11
  Advance: 10
  StrafeRight: 7
  Attack1: 6
  EvadeBack: 4
  PatrolStepRight: 3
  StrafeLeft: 1
  SearchTurnLeft: 1

Override Counts:
========================================

========== Episode 8 Summary ==========
Actor actor_0 | Policy Step: 16 |  Map: castle | 
Result: Boss Loss | Steps: 49 | Duration: 102.09 sec | 
Selected Return: -7.37 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -1.57 | 

Actions:
  Advance: 10
  Hold: 0
  StrafeLeft: 5
  StrafeRight: 8
  SearchTurnLeft: 3
  SearchTurnRight: 3
  EvadeBack: 2
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 5
  Attack2: 12
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 24 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 1 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 20.00 | 
    Player -> Boss: 480.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 20.00 | 
  Raw Damage:
    Boss -> Player: 20.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.2000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.8000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=42
    TP=34 | TN=5 | FP=1 | FN=2
    Accuracy=92.86% | Precision=97.14% | Recall=94.44%
    Specificity=83.33% | F1=95.77%
  Movement: N=18
    TP=17 | TN=0 | FP=1 | FN=0
    Accuracy=94.44% | Precision=94.44% | Recall=100.00%
    Specificity=0.00% | F1=97.14%
  Search: N=7
    TP=0 | TN=5 | FP=0 | FN=2
    Accuracy=71.43% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=17
    TP=17 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%

Movement:
  Advance:
    Attempts: 10 | Completed: 10 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: +26.49
  StrafeLeft:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 4 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +150.39
  StrafeRight:
    Attempts: 8 | Completed: 7 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 6 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +64.78

Search:
  SearchTurnLeft:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 2 | Failed: 1
    Maintained: 0 | Lost: 0
    Reacquire Rate: 66.67%
    Mean Start Distance: 219.81
    Mean End Distance: 298.71
  SearchTurnRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 2 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 100.00%
    Mean Start Distance: 360.70
    Mean End Distance: 223.72
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 339.35
    Mean End Distance: 438.54

Ground Truth Coverage:
  Advance: Measured=6 | Proxy=3 | Missing=1 | Completed=10 | Proxy Mean ΔDistance=+6.87
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=7 | Proxy=0 | Missing=0 | Completed=7 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 5 | Completed: 4 | Interrupted: 1
  Attribution Coverage: 5/5
  Hit Actions: 0 | Miss Actions: 4 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 40.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 330.96 | N=5
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 326.72
  Mean Duration: 1.92 sec | N=4
  Abort Reasons: {'episode_terminal': 1}
Attack2:
  Attempts: 12 | Completed: 12 | Interrupted: 0
  Attribution Coverage: 12/12
  Hit Actions: 1 | Miss Actions: 11 | Attributed Hit Rate: 8.33%
  Damage Dealt: 20.00 | Damage Taken: 240.00
  Damage per Matched Attempt: 1.67
  Mean Start Distance: 258.77 | N=12
  Mean Hit Start Distance: 85.39
  Mean Miss Start Distance: 274.53
  Mean Duration: 2.50 sec | N=12
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 49
Overrides: 0
Override Rate: 0.00%
Dispatches: 49
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 12
  Advance: 10
  StrafeRight: 8
  StrafeLeft: 5
  Attack1: 5
  SearchTurnRight: 3
  SearchTurnLeft: 3
  EvadeBack: 2
  PatrolStepRight: 1

Override Counts:
========================================

========== Episode 9 Summary ==========
Actor actor_0 | Policy Step: 17 |  Map: castle | 
Result: Boss Loss | Steps: 34 | Duration: 103.05 sec | 
Selected Return: -7.07 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -1.27 | 

Actions:
  Advance: 5
  Hold: 0
  StrafeLeft: 3
  StrafeRight: 6
  SearchTurnLeft: 2
  SearchTurnRight: 1
  EvadeBack: 4
  PatrolRight: 1
  PatrolLeft: 1
  Attack1: 5
  Attack2: 6
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 20 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 4 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 24 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 20.00 | 
    Player -> Boss: 420.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 80.00 | 
  Raw Damage:
    Boss -> Player: 20.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.2000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.8000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=25
    TP=18 | TN=3 | FP=2 | FN=2
    Accuracy=84.00% | Precision=90.00% | Recall=90.00%
    Specificity=60.00% | F1=90.00%
  Movement: N=9
    TP=9 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=5
    TP=0 | TN=3 | FP=0 | FN=2
    Accuracy=60.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=11
    TP=9 | TN=0 | FP=2 | FN=0
    Accuracy=81.82% | Precision=81.82% | Recall=100.00%
    Specificity=0.00% | F1=90.00%

Movement:
  Advance:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -216.84
  StrafeLeft:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +361.53
  StrafeRight:
    Attempts: 6 | Completed: 5 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 3 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +22.90

Search:
  SearchTurnLeft:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 2
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 163.41
    Mean End Distance: 300.42
  SearchTurnRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 1356.97
    Mean End Distance: 825.07
  PatrolStepLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 121.63
    Mean End Distance: 191.27
  PatrolStepRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 251.49
    Mean End Distance: 297.90

Ground Truth Coverage:
  Advance: Measured=1 | Proxy=3 | Missing=1 | Completed=5 | Proxy Mean ΔDistance=+136.49
  PatrolStepLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 5 | Completed: 5 | Interrupted: 0
  Attribution Coverage: 5/5
  Hit Actions: 0 | Miss Actions: 5 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 60.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 306.38 | N=5
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 306.38
  Mean Duration: 1.93 sec | N=5
  Abort Reasons: None
Attack2:
  Attempts: 6 | Completed: 6 | Interrupted: 0
  Attribution Coverage: 6/6
  Hit Actions: 1 | Miss Actions: 5 | Attributed Hit Rate: 16.67%
  Damage Dealt: 20.00 | Damage Taken: 80.00
  Damage per Matched Attempt: 3.33
  Mean Start Distance: 226.33 | N=6
  Mean Hit Start Distance: 94.84
  Mean Miss Start Distance: 252.63
  Mean Duration: 2.48 sec | N=6
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 34
Overrides: 0
Override Rate: 0.00%
Dispatches: 34
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  StrafeRight: 6
  Attack2: 6
  Advance: 5
  Attack1: 5
  EvadeBack: 4
  StrafeLeft: 3
  SearchTurnLeft: 2
  SearchTurnRight: 1
  PatrolStepRight: 1
  PatrolStepLeft: 1

Override Counts:
========================================

========== Episode 10 Summary ==========
Actor actor_0 | Policy Step: 18 |  Map: castle | 
Result: Boss Loss | Steps: 41 | Duration: 95.06 sec | 
Selected Return: -7.64 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -1.64 | 

Actions:
  Advance: 7
  Hold: 0
  StrafeLeft: 2
  StrafeRight: 10
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 4
  PatrolRight: 2
  PatrolLeft: 0
  Attack1: 5
  Attack2: 9
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 24 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 1 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 480.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 20.00 | 
  Raw Damage:
    Boss -> Player: 0.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.0000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -1.0000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=31
    TP=24 | TN=3 | FP=3 | FN=1
    Accuracy=87.10% | Precision=88.89% | Recall=96.00%
    Specificity=50.00% | F1=92.31%
  Movement: N=13
    TP=13 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=4
    TP=0 | TN=3 | FP=0 | FN=1
    Accuracy=75.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=14
    TP=11 | TN=0 | FP=3 | FN=0
    Accuracy=78.57% | Precision=78.57% | Recall=100.00%
    Specificity=0.00% | F1=88.00%

Movement:
  Advance:
    Attempts: 7 | Completed: 7 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: -56.90
  StrafeLeft:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +136.22
  StrafeRight:
    Attempts: 10 | Completed: 7 | Aborted: 3
    Abort Reasons: notseeplayer_rejected=2, episode_terminal=1
    Failure Signals: None
    Closer: 4 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: +115.71

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 1 | Failed: 1
    Maintained: 0 | Lost: 0
    Reacquire Rate: 50.00%
    Mean Start Distance: 147.25
    Mean End Distance: 364.64
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 641.19
    Mean End Distance: 533.22

Ground Truth Coverage:
  Advance: Measured=3 | Proxy=3 | Missing=1 | Completed=7 | Proxy Mean ΔDistance=-94.07
  PatrolStepRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=7 | Proxy=0 | Missing=0 | Completed=7 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 5 | Completed: 5 | Interrupted: 0
  Attribution Coverage: 5/5
  Hit Actions: 0 | Miss Actions: 5 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 40.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 254.41 | N=5
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 254.41
  Mean Duration: 1.94 sec | N=5
  Abort Reasons: None
Attack2:
  Attempts: 9 | Completed: 9 | Interrupted: 0
  Attribution Coverage: 9/9
  Hit Actions: 0 | Miss Actions: 9 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 160.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 253.57 | N=9
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 253.57
  Mean Duration: 2.48 sec | N=9
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 41
Overrides: 0
Override Rate: 0.00%
Dispatches: 41
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  StrafeRight: 10
  Attack2: 9
  Advance: 7
  Attack1: 5
  EvadeBack: 4
  PatrolStepRight: 2
  SearchTurnRight: 2
  StrafeLeft: 2

Override Counts:
========================================
備註: 這場雖然沒有打中我，但我覺得攻擊時機算抓得不錯的了

========== Episode 11 Summary ==========
Actor actor_0 | Policy Step: 19 |  Map: castle | 
Result: Boss Loss | Steps: 38 | Duration: 85.50 sec | 
Selected Return: -7.52 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -1.52 | 

Actions:
  Advance: 11
  Hold: 0
  StrafeLeft: 3
  StrafeRight: 3
  SearchTurnLeft: 2
  SearchTurnRight: 1
  EvadeBack: 5
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 3
  Attack2: 10
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 460.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 40.00 | 
  Raw Damage:
    Boss -> Player: 0.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.0000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -1.0000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=25
    TP=21 | TN=2 | FP=1 | FN=1
    Accuracy=92.00% | Precision=95.45% | Recall=95.45%
    Specificity=66.67% | F1=95.45%
  Movement: N=9
    TP=9 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=3
    TP=0 | TN=2 | FP=0 | FN=1
    Accuracy=66.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=13
    TP=12 | TN=0 | FP=1 | FN=0
    Accuracy=92.31% | Precision=92.31% | Recall=100.00%
    Specificity=0.00% | F1=96.00%

Movement:
  Advance:
    Attempts: 11 | Completed: 10 | Aborted: 1
    Abort Reasons: episode_terminal=1
    Failure Signals: None
    Closer: 2 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +11.27
  StrafeLeft:
    Attempts: 3 | Completed: 2 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 1 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +109.78
  StrafeRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -25.71

Search:
  SearchTurnLeft:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 2
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 125.11
    Mean End Distance: 125.11
  SearchTurnRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 404.89
    Mean End Distance: 111.43
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00

Ground Truth Coverage:
  Advance: Measured=4 | Proxy=6 | Missing=0 | Completed=10 | Proxy Mean ΔDistance=+31.67
  SearchTurnLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 3 | Completed: 3 | Interrupted: 0
  Attribution Coverage: 3/3
  Hit Actions: 0 | Miss Actions: 3 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 0.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 157.40 | N=3
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 157.40
  Mean Duration: 1.90 sec | N=3
  Abort Reasons: None
Attack2:
  Attempts: 10 | Completed: 10 | Interrupted: 0
  Attribution Coverage: 10/10
  Hit Actions: 0 | Miss Actions: 10 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 220.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 260.55 | N=10
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 260.55
  Mean Duration: 2.49 sec | N=10
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 38
Overrides: 0
Override Rate: 0.00%
Dispatches: 38
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 11
  Attack2: 10
  EvadeBack: 5
  Attack1: 3
  StrafeLeft: 3
  StrafeRight: 3
  SearchTurnLeft: 2
  SearchTurnRight: 1

Override Counts:
========================================
備註: 這場的attack2變多了

========== Episode 12 Summary ==========
Actor actor_0 | Policy Step: 20 |  Map: castle | 
Result: Boss Loss | Steps: 36 | Duration: 81.09 sec | 
Selected Return: -6.75 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -1.15 | 

Actions:
  Advance: 7
  Hold: 0
  StrafeLeft: 3
  StrafeRight: 3
  SearchTurnLeft: 3
  SearchTurnRight: 8
  EvadeBack: 2
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 1
  Attack2: 9
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 22 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 3 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 40.00 | 
    Player -> Boss: 440.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 60.00 | 
  Raw Damage:
    Boss -> Player: 40.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.4000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.6000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=28
    TP=16 | TN=9 | FP=1 | FN=2
    Accuracy=89.29% | Precision=94.12% | Recall=88.89%
    Specificity=90.00% | F1=91.43%
  Movement: N=7
    TP=7 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=11
    TP=0 | TN=9 | FP=0 | FN=2
    Accuracy=81.82% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=10
    TP=9 | TN=0 | FP=1 | FN=0
    Accuracy=90.00% | Precision=90.00% | Recall=100.00%
    Specificity=0.00% | F1=94.74%

Movement:
  Advance:
    Attempts: 7 | Completed: 7 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +70.66
  StrafeLeft:
    Attempts: 3 | Completed: 2 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 1 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +183.09
  StrafeRight:
    Attempts: 3 | Completed: 2 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 1 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +5.15

Search:
  SearchTurnLeft:
    Attempts: 3 | Completed: 2 | Aborted: 1
    Reacquired: 0 | Failed: 2
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 215.11
    Mean End Distance: 202.00
  SearchTurnRight:
    Attempts: 8 | Completed: 8 | Aborted: 0
    Reacquired: 1 | Failed: 5
    Maintained: 1 | Lost: 1
    Reacquire Rate: 16.67%
    Mean Start Distance: 348.38
    Mean End Distance: 258.45
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00

Ground Truth Coverage:
  Advance: Measured=3 | Proxy=3 | Missing=1 | Completed=7 | Proxy Mean ΔDistance=-56.36
  SearchTurnLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=8 | Proxy=0 | Missing=0 | Completed=8 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 1 | Completed: 1 | Interrupted: 0
  Attribution Coverage: 1/1
  Hit Actions: 0 | Miss Actions: 1 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 0.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 433.12 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 433.12
  Mean Duration: 1.91 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 9 | Completed: 9 | Interrupted: 0
  Attribution Coverage: 9/9
  Hit Actions: 2 | Miss Actions: 7 | Attributed Hit Rate: 22.22%
  Damage Dealt: 40.00 | Damage Taken: 160.00
  Damage per Matched Attempt: 4.44
  Mean Start Distance: 240.26 | N=9
  Mean Hit Start Distance: 90.39
  Mean Miss Start Distance: 283.08
  Mean Duration: 2.49 sec | N=9
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 36
Overrides: 0
Override Rate: 0.00%
Dispatches: 36
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 9
  SearchTurnRight: 8
  Advance: 7
  StrafeLeft: 3
  StrafeRight: 3
  SearchTurnLeft: 3
  EvadeBack: 2
  Attack1: 1

Override Counts:
========================================

========== Episode 13 Summary ==========
Actor actor_0 | Policy Step: 21 |  Map: castle | 
Result: Boss Loss | Steps: 42 | Duration: 128.66 sec | 
Selected Return: -7.33 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -1.53 | 

Actions:
  Advance: 5
  Hold: 0
  StrafeLeft: 3
  StrafeRight: 14
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 4
  PatrolRight: 2
  PatrolLeft: 0
  Attack1: 4
  Attack2: 9
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 24 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 1 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 20.00 | 
    Player -> Boss: 480.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 20.00 | 
  Raw Damage:
    Boss -> Player: 20.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.2000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.8000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=34
    TP=27 | TN=2 | FP=4 | FN=1
    Accuracy=85.29% | Precision=87.10% | Recall=96.43%
    Specificity=33.33% | F1=91.53%
  Movement: N=18
    TP=18 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=3
    TP=0 | TN=2 | FP=0 | FN=1
    Accuracy=66.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=13
    TP=9 | TN=0 | FP=4 | FN=0
    Accuracy=69.23% | Precision=69.23% | Recall=100.00%
    Specificity=0.00% | F1=81.82%

Movement:
  Advance:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +49.53
  StrafeLeft:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: -58.99
  StrafeRight:
    Attempts: 14 | Completed: 11 | Aborted: 3
    Abort Reasons: notseeplayer_rejected=2, episode_terminal=1
    Failure Signals: None
    Closer: 5 | Farther: 6 | Unchanged: 0
    Mean ΔDistance: -3.68

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 912.50
    Mean End Distance: 314.42
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 2
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 189.07
    Mean End Distance: 217.57

Ground Truth Coverage:
  Advance: Measured=3 | Proxy=2 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=-162.94
  PatrolStepRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=11 | Proxy=0 | Missing=0 | Completed=11 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 4 | Completed: 4 | Interrupted: 0
  Attribution Coverage: 4/4
  Hit Actions: 0 | Miss Actions: 4 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 20.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 212.93 | N=4
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 212.93
  Mean Duration: 1.91 sec | N=4
  Abort Reasons: None
Attack2:
  Attempts: 9 | Completed: 9 | Interrupted: 0
  Attribution Coverage: 9/9
  Hit Actions: 1 | Miss Actions: 8 | Attributed Hit Rate: 11.11%
  Damage Dealt: 20.00 | Damage Taken: 160.00
  Damage per Matched Attempt: 2.22
  Mean Start Distance: 294.82 | N=9
  Mean Hit Start Distance: 159.04
  Mean Miss Start Distance: 311.79
  Mean Duration: 2.50 sec | N=9
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 42
Overrides: 0
Override Rate: 0.00%
Dispatches: 42
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  StrafeRight: 14
  Attack2: 9
  Advance: 5
  EvadeBack: 4
  Attack1: 4
  StrafeLeft: 3
  PatrolStepRight: 2
  SearchTurnRight: 1

Override Counts:
========================================

========== Episode 14 Summary ==========
Actor actor_0 | Policy Step: 22 |  Map: castle | 
Result: Boss Loss | Steps: 42 | Duration: 94.42 sec | 
Selected Return: -7.53 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -1.73 | 

Actions:
  Advance: 19
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 0
  SearchTurnLeft: 0
  SearchTurnRight: 0
  EvadeBack: 2
  PatrolRight: 2
  PatrolLeft: 0
  Attack1: 6
  Attack2: 13
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 22 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 3 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 20.00 | 
    Player -> Boss: 440.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 60.00 | 
  Raw Damage:
    Boss -> Player: 20.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.2000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.8000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=31
    TP=18 | TN=1 | FP=11 | FN=1
    Accuracy=61.29% | Precision=62.07% | Recall=94.74%
    Specificity=8.33% | F1=75.00%
  Movement: N=10
    TP=6 | TN=0 | FP=4 | FN=0
    Accuracy=60.00% | Precision=60.00% | Recall=100.00%
    Specificity=0.00% | F1=75.00%
  Search: N=2
    TP=0 | TN=1 | FP=0 | FN=1
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=19
    TP=12 | TN=0 | FP=7 | FN=0
    Accuracy=63.16% | Precision=63.16% | Recall=100.00%
    Specificity=0.00% | F1=77.42%

Movement:
  Advance:
    Attempts: 19 | Completed: 19 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 7 | Unchanged: 0
    Mean ΔDistance: -45.41
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 334.53
    Mean End Distance: 221.88

Ground Truth Coverage:
  Advance: Measured=10 | Proxy=9 | Missing=0 | Completed=19 | Proxy Mean ΔDistance=-37.66
  PatrolStepRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 6 | Completed: 5 | Interrupted: 1
  Attribution Coverage: 6/6
  Hit Actions: 0 | Miss Actions: 5 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 60.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 244.84 | N=6
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 219.77
  Mean Duration: 1.95 sec | N=5
  Abort Reasons: {'episode_terminal': 1}
Attack2:
  Attempts: 13 | Completed: 13 | Interrupted: 0
  Attribution Coverage: 13/13
  Hit Actions: 1 | Miss Actions: 12 | Attributed Hit Rate: 7.69%
  Damage Dealt: 20.00 | Damage Taken: 300.00
  Damage per Matched Attempt: 1.54
  Mean Start Distance: 291.20 | N=13
  Mean Hit Start Distance: 80.56
  Mean Miss Start Distance: 308.75
  Mean Duration: 2.50 sec | N=13
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 42
Overrides: 0
Override Rate: 0.00%
Dispatches: 42
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 19
  Attack2: 13
  Attack1: 6
  PatrolStepRight: 2
  EvadeBack: 2

Override Counts:
========================================

========== Episode 15 Summary ==========
Actor actor_0 | Policy Step: 23 |  Map: castle | 
Result: Boss Loss | Steps: 36 | Duration: 67.20 sec | 
Selected Return: -7.27 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -1.27 | 

Actions:
  Advance: 14
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 5
  SearchTurnLeft: 2
  SearchTurnRight: 3
  EvadeBack: 2
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 3
  Attack2: 7
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 21 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 4 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 420.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 80.00 | 
  Raw Damage:
    Boss -> Player: 0.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.0000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -1.0000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=23
    TP=13 | TN=4 | FP=5 | FN=1
    Accuracy=73.91% | Precision=72.22% | Recall=92.86%
    Specificity=44.44% | F1=81.25%
  Movement: N=8
    TP=7 | TN=0 | FP=1 | FN=0
    Accuracy=87.50% | Precision=87.50% | Recall=100.00%
    Specificity=0.00% | F1=93.33%
  Search: N=5
    TP=0 | TN=4 | FP=0 | FN=1
    Accuracy=80.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=10
    TP=6 | TN=0 | FP=4 | FN=0
    Accuracy=60.00% | Precision=60.00% | Recall=100.00%
    Specificity=0.00% | F1=75.00%

Movement:
  Advance:
    Attempts: 14 | Completed: 14 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +23.21
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 5 | Completed: 3 | Aborted: 2
    Abort Reasons: notseeplayer_rejected=2
    Failure Signals: None
    Closer: 1 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: -121.66

Search:
  SearchTurnLeft:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 2
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 163.20
    Mean End Distance: 204.37
  SearchTurnRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 0 | Failed: 2
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 326.24
    Mean End Distance: 191.38
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00

Ground Truth Coverage:
  Advance: Measured=5 | Proxy=7 | Missing=2 | Completed=14 | Proxy Mean ΔDistance=+50.55
  SearchTurnLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 3 | Completed: 3 | Interrupted: 0
  Attribution Coverage: 3/3
  Hit Actions: 0 | Miss Actions: 3 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 60.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 148.00 | N=3
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 148.00
  Mean Duration: 1.91 sec | N=3
  Abort Reasons: None
Attack2:
  Attempts: 7 | Completed: 7 | Interrupted: 0
  Attribution Coverage: 7/7
  Hit Actions: 0 | Miss Actions: 7 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 140.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 276.26 | N=7
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 276.26
  Mean Duration: 2.50 sec | N=7
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 36
Overrides: 0
Override Rate: 0.00%
Dispatches: 36
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 14
  Attack2: 7
  StrafeRight: 5
  SearchTurnRight: 3
  Attack1: 3
  EvadeBack: 2
  SearchTurnLeft: 2

Override Counts:
========================================

========== Episode 16 Summary ==========
Actor actor_0 | Policy Step: 24 |  Map: castle | 
Result: Boss Loss | Steps: 26 | Duration: 67.88 sec | 
Selected Return: -6.88 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -1.08 | 

Actions:
  Advance: 6
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 3
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 2
  PatrolRight: 2
  PatrolLeft: 0
  Attack1: 0
  Attack2: 12
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 22 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 3 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 20.00 | 
    Player -> Boss: 440.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 60.00 | 
  Raw Damage:
    Boss -> Player: 20.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.2000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.8000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=21
    TP=14 | TN=2 | FP=4 | FN=1
    Accuracy=76.19% | Precision=77.78% | Recall=93.33%
    Specificity=33.33% | F1=84.85%
  Movement: N=6
    TP=6 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=3
    TP=0 | TN=2 | FP=0 | FN=1
    Accuracy=66.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=12
    TP=8 | TN=0 | FP=4 | FN=0
    Accuracy=66.67% | Precision=66.67% | Recall=100.00%
    Specificity=0.00% | F1=80.00%

Movement:
  Advance:
    Attempts: 6 | Completed: 6 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +111.52
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -5.34

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 1 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 100.00%
    Mean Start Distance: 108.02
    Mean End Distance: 70.32
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 0 | Lost: 1
    Reacquire Rate: 0.00%
    Mean Start Distance: 306.65
    Mean End Distance: 102.76

Ground Truth Coverage:
  Advance: Measured=3 | Proxy=3 | Missing=0 | Completed=6 | Proxy Mean ΔDistance=-135.43
  PatrolStepRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 0 | Completed: 0 | Interrupted: 0
  Attribution Coverage: 0/0
  Hit Actions: 0 | Miss Actions: 0 | Attributed Hit Rate: N/A
  Damage Dealt: 0.00 | Damage Taken: 0.00
  Damage per Matched Attempt: N/A
  Mean Start Distance: N/A | N=0
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: N/A
  Mean Duration: N/A | N=0
  Abort Reasons: None
Attack2:
  Attempts: 12 | Completed: 11 | Interrupted: 1
  Attribution Coverage: 12/12
  Hit Actions: 1 | Miss Actions: 10 | Attributed Hit Rate: 9.09%
  Damage Dealt: 20.00 | Damage Taken: 260.00
  Damage per Matched Attempt: 1.67
  Mean Start Distance: 222.39 | N=12
  Mean Hit Start Distance: 218.48
  Mean Miss Start Distance: 206.76
  Mean Duration: 2.50 sec | N=11
  Abort Reasons: {'episode_terminal': 1}
========== Policy Evaluation ==========
Proposals: 26
Overrides: 0
Override Rate: 0.00%
Dispatches: 26
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 12
  Advance: 6
  StrafeRight: 3
  PatrolStepRight: 2
  EvadeBack: 2
  SearchTurnRight: 1

Override Counts:
========================================

========== Episode 17 Summary ==========
Actor actor_0 | Policy Step: 25 |  Map: castle | 
Result: Boss Loss | Steps: 24 | Duration: 87.75 sec | 
Selected Return: -6.99 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.99 | 

Actions:
  Advance: 5
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 3
  SearchTurnLeft: 0
  SearchTurnRight: 3
  EvadeBack: 3
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 2
  Attack2: 7
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 22 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 3 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 440.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 60.00 | 
  Raw Damage:
    Boss -> Player: 0.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.0000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -1.0000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=18
    TP=11 | TN=3 | FP=3 | FN=1
    Accuracy=77.78% | Precision=78.57% | Recall=91.67%
    Specificity=50.00% | F1=84.62%
  Movement: N=5
    TP=5 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=4
    TP=0 | TN=3 | FP=0 | FN=1
    Accuracy=75.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=9
    TP=6 | TN=0 | FP=3 | FN=0
    Accuracy=66.67% | Precision=66.67% | Recall=100.00%
    Specificity=0.00% | F1=80.00%

Movement:
  Advance:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +12.37
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +79.57

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 0 | Failed: 2
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 437.45
    Mean End Distance: 331.35
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 1 | Completed: 0 | Aborted: 1
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00

Ground Truth Coverage:
  Advance: Measured=2 | Proxy=3 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+98.30
  SearchTurnRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 2 | Completed: 2 | Interrupted: 0
  Attribution Coverage: 2/2
  Hit Actions: 0 | Miss Actions: 2 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 40.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 167.20 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 167.20
  Mean Duration: 1.90 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 7 | Completed: 7 | Interrupted: 0
  Attribution Coverage: 7/7
  Hit Actions: 0 | Miss Actions: 7 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 200.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 167.31 | N=7
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 167.31
  Mean Duration: 2.49 sec | N=7
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 24
Overrides: 0
Override Rate: 0.00%
Dispatches: 24
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 7
  Advance: 5
  SearchTurnRight: 3
  EvadeBack: 3
  StrafeRight: 3
  Attack1: 2
  PatrolStepRight: 1

Override Counts:
========================================

========== Episode 18 Summary ==========
Actor actor_0 | Policy Step: 25 |  Map: castle | 
Result: Boss Loss | Steps: 41 | Duration: 79.47 sec | 
Selected Return: -7.19 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -1.59 | 

Actions:
  Advance: 11
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 7
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 1
  PatrolRight: 2
  PatrolLeft: 0
  Attack1: 4
  Attack2: 14
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 22 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 3 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 40.00 | 
    Player -> Boss: 440.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 60.00 | 
  Raw Damage:
    Boss -> Player: 40.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.4000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.6000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=37
    TP=27 | TN=3 | FP=6 | FN=1
    Accuracy=81.08% | Precision=81.82% | Recall=96.43%
    Specificity=33.33% | F1=88.52%
  Movement: N=15
    TP=13 | TN=0 | FP=2 | FN=0
    Accuracy=86.67% | Precision=86.67% | Recall=100.00%
    Specificity=0.00% | F1=92.86%
  Search: N=4
    TP=0 | TN=3 | FP=0 | FN=1
    Accuracy=75.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=18
    TP=14 | TN=0 | FP=4 | FN=0
    Accuracy=77.78% | Precision=77.78% | Recall=100.00%
    Specificity=0.00% | F1=87.50%

Movement:
  Advance:
    Attempts: 11 | Completed: 11 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 6 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +44.67
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 7 | Completed: 7 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 4 | Farther: 2 | Unchanged: 1
    Mean ΔDistance: -25.56

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 1 | Failed: 1
    Maintained: 0 | Lost: 0
    Reacquire Rate: 50.00%
    Mean Start Distance: 138.55
    Mean End Distance: 119.60
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 1 | Failed: 0
    Maintained: 0 | Lost: 1
    Reacquire Rate: 100.00%
    Mean Start Distance: 326.30
    Mean End Distance: 97.16

Ground Truth Coverage:
  Advance: Measured=8 | Proxy=3 | Missing=0 | Completed=11 | Proxy Mean ΔDistance=+32.68
  PatrolStepRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=7 | Proxy=0 | Missing=0 | Completed=7 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 4 | Completed: 4 | Interrupted: 0
  Attribution Coverage: 4/4
  Hit Actions: 0 | Miss Actions: 4 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 40.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 278.14 | N=4
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 278.14
  Mean Duration: 1.91 sec | N=4
  Abort Reasons: None
Attack2:
  Attempts: 14 | Completed: 14 | Interrupted: 0
  Attribution Coverage: 14/14
  Hit Actions: 2 | Miss Actions: 12 | Attributed Hit Rate: 14.29%
  Damage Dealt: 40.00 | Damage Taken: 280.00
  Damage per Matched Attempt: 2.86
  Mean Start Distance: 186.36 | N=14
  Mean Hit Start Distance: 124.38
  Mean Miss Start Distance: 196.69
  Mean Duration: 2.49 sec | N=14
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 41
Overrides: 0
Override Rate: 0.00%
Dispatches: 41
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 14
  Advance: 11
  StrafeRight: 7
  Attack1: 4
  PatrolStepRight: 2
  SearchTurnRight: 2
  EvadeBack: 1

Override Counts:
========================================

========== Episode 19 Summary ==========
Actor actor_0 | Policy Step: 26 |  Map: castle | 
Result: Boss Loss | Steps: 32 | Duration: 61.33 sec | 
Selected Return: -7.23 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -1.23 | 

Actions:
  Advance: 9
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 3
  SearchTurnLeft: 1
  SearchTurnRight: 5
  EvadeBack: 1
  PatrolRight: 2
  PatrolLeft: 0
  Attack1: 0
  Attack2: 11
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 20 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 5 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 400.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 100.00 | 
  Raw Damage:
    Boss -> Player: 0.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.0000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -1.0000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=25
    TP=15 | TN=5 | FP=2 | FN=3
    Accuracy=80.00% | Precision=88.24% | Recall=83.33%
    Specificity=71.43% | F1=85.71%
  Movement: N=6
    TP=6 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=8
    TP=0 | TN=5 | FP=0 | FN=3
    Accuracy=62.50% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=11
    TP=9 | TN=0 | FP=2 | FN=0
    Accuracy=81.82% | Precision=81.82% | Recall=100.00%
    Specificity=0.00% | F1=90.00%

Movement:
  Advance:
    Attempts: 9 | Completed: 9 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 4 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +96.66
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 3 | Completed: 2 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 0 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: -306.72

Search:
  SearchTurnLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 101.46
    Mean End Distance: 101.46
  SearchTurnRight:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Reacquired: 1 | Failed: 3
    Maintained: 0 | Lost: 1
    Reacquire Rate: 25.00%
    Mean Start Distance: 172.50
    Mean End Distance: 170.51
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 2 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 450.67
    Mean End Distance: 389.05

Ground Truth Coverage:
  Advance: Measured=4 | Proxy=4 | Missing=1 | Completed=9 | Proxy Mean ΔDistance=-113.70
  PatrolStepRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 0 | Completed: 0 | Interrupted: 0
  Attribution Coverage: 0/0
  Hit Actions: 0 | Miss Actions: 0 | Attributed Hit Rate: N/A
  Damage Dealt: 0.00 | Damage Taken: 0.00
  Damage per Matched Attempt: N/A
  Mean Start Distance: N/A | N=0
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: N/A
  Mean Duration: N/A | N=0
  Abort Reasons: None
Attack2:
  Attempts: 11 | Completed: 11 | Interrupted: 0
  Attribution Coverage: 11/11
  Hit Actions: 0 | Miss Actions: 11 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 200.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 308.43 | N=11
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 308.43
  Mean Duration: 2.49 sec | N=11
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 32
Overrides: 0
Override Rate: 0.00%
Dispatches: 32
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 11
  Advance: 9
  SearchTurnRight: 5
  StrafeRight: 3
  PatrolStepRight: 2
  EvadeBack: 1
  SearchTurnLeft: 1

Override Counts:
========================================

========== Episode 20 Summary ==========
Actor actor_0 | Policy Step: 27 |  Map: castle | 
Result: Boss Win | Steps: 19 | Duration: 160.47 sec | 
Selected Return: +4.20 | 

Reward Channels:
  High: +5.00 |   Medium: +0.04 |   Low: -0.84 | 

Actions:
  Advance: 1
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 1
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 5
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 2
  Attack2: 9
=====================================
Attributed Hits:
  Boss -> Player: 5 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 1 | 

Raw UE Hit Events:
  Boss -> Player: 5 |   Player -> Boss: 24 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 100.00 | 
    Player -> Boss: 460.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 20.00 | 
  Raw Damage:
    Boss -> Player: 100.00/ 100.00 | 
    Player -> Boss: 480.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 1.0000 | 
    Damage Taken (Player -> Boss): 0.9600 | 
    Net Damage (Dealt - Taken): 0.0400 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=13
    TP=12 | TN=0 | FP=0 | FN=1
    Accuracy=92.31% | Precision=100.00% | Recall=92.31%
    Specificity=N/A | F1=96.00%
  Movement: N=1
    TP=1 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=1
    TP=0 | TN=0 | FP=0 | FN=1
    Accuracy=0.00% | Precision=N/A | Recall=0.00%
    Specificity=N/A | F1=0.00%
  Attack: N=11
    TP=11 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%

Movement:
  Advance:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +362.93
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 1 | Completed: 0 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 658.26
    Mean End Distance: 185.94
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00

Ground Truth Coverage:
  Advance: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 2 | Completed: 2 | Interrupted: 0
  Attribution Coverage: 2/2
  Hit Actions: 1 | Miss Actions: 1 | Attributed Hit Rate: 50.00%
  Damage Dealt: 20.00 | Damage Taken: 20.00
  Damage per Matched Attempt: 10.00
  Mean Start Distance: 291.36 | N=2
  Mean Hit Start Distance: 170.99
  Mean Miss Start Distance: 411.74
  Mean Duration: 1.94 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 9 | Completed: 8 | Interrupted: 1
  Attribution Coverage: 9/9
  Hit Actions: 3 | Miss Actions: 5 | Attributed Hit Rate: 37.50%
  Damage Dealt: 80.00 | Damage Taken: 260.00
  Damage per Matched Attempt: 8.89
  Mean Start Distance: 184.07 | N=9
  Mean Hit Start Distance: 162.40
  Mean Miss Start Distance: 214.69
  Mean Duration: 2.49 sec | N=8
  Abort Reasons: {'episode_terminal': 1}
========== Policy Evaluation ==========
Proposals: 19
Overrides: 0
Override Rate: 0.00%
Dispatches: 19
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 9
  EvadeBack: 5
  Attack1: 2
  SearchTurnRight: 1
  StrafeRight: 1
  Advance: 1

Override Counts:
========================================
備註: 這場根本是一直丟攻擊，玩家正面進攻時剛好被打到

========== Episode 21 Summary ==========
Actor actor_0 | Policy Step: 27 |  Map: castle | 
Result: Boss Loss | Steps: 27 | Duration: 59.84 sec | 
Selected Return: -6.52 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -0.92 | 

Actions:
  Advance: 7
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 2
  SearchTurnLeft: 0
  SearchTurnRight: 5
  EvadeBack: 3
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 2
  Attack2: 8
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 22 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 3 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 40.00 | 
    Player -> Boss: 440.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 60.00 | 
  Raw Damage:
    Boss -> Player: 40.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.4000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.6000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=19
    TP=11 | TN=3 | FP=3 | FN=2
    Accuracy=73.68% | Precision=78.57% | Recall=84.62%
    Specificity=50.00% | F1=81.48%
  Movement: N=4
    TP=4 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=5
    TP=0 | TN=3 | FP=0 | FN=2
    Accuracy=60.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=10
    TP=7 | TN=0 | FP=3 | FN=0
    Accuracy=70.00% | Precision=70.00% | Recall=100.00%
    Specificity=0.00% | F1=82.35%

Movement:
  Advance:
    Attempts: 7 | Completed: 7 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +345.99
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +25.16

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 5 | Completed: 4 | Aborted: 1
    Reacquired: 1 | Failed: 1
    Maintained: 1 | Lost: 1
    Reacquire Rate: 50.00%
    Mean Start Distance: 430.57
    Mean End Distance: 229.16
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00

Ground Truth Coverage:
  Advance: Measured=2 | Proxy=5 | Missing=0 | Completed=7 | Proxy Mean ΔDistance=-76.40
  SearchTurnRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 2 | Completed: 2 | Interrupted: 0
  Attribution Coverage: 2/2
  Hit Actions: 1 | Miss Actions: 1 | Attributed Hit Rate: 50.00%
  Damage Dealt: 20.00 | Damage Taken: 20.00
  Damage per Matched Attempt: 10.00
  Mean Start Distance: 295.85 | N=2
  Mean Hit Start Distance: 493.16
  Mean Miss Start Distance: 98.54
  Mean Duration: 1.95 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 8 | Completed: 8 | Interrupted: 0
  Attribution Coverage: 8/8
  Hit Actions: 1 | Miss Actions: 7 | Attributed Hit Rate: 12.50%
  Damage Dealt: 20.00 | Damage Taken: 240.00
  Damage per Matched Attempt: 2.50
  Mean Start Distance: 189.52 | N=8
  Mean Hit Start Distance: 266.54
  Mean Miss Start Distance: 178.51
  Mean Duration: 2.52 sec | N=8
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 27
Overrides: 0
Override Rate: 0.00%
Dispatches: 27
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 8
  Advance: 7
  SearchTurnRight: 5
  EvadeBack: 3
  StrafeRight: 2
  Attack1: 2

Override Counts:
========================================

========== Episode 22 Summary ==========
Actor actor_0 | Policy Step: 28 |  Map: castle | 
Result: Boss Loss | Steps: 25 | Duration: 86.75 sec | 
Selected Return: -6.76 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.96 | 

Actions:
  Advance: 5
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 1
  SearchTurnLeft: 1
  SearchTurnRight: 3
  EvadeBack: 6
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 0
  Attack2: 9
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 24 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 1 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 20.00 | 
    Player -> Boss: 480.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 20.00 | 
  Raw Damage:
    Boss -> Player: 20.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.2000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.8000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=18
    TP=12 | TN=1 | FP=2 | FN=3
    Accuracy=72.22% | Precision=85.71% | Recall=80.00%
    Specificity=33.33% | F1=82.76%
  Movement: N=5
    TP=4 | TN=0 | FP=1 | FN=0
    Accuracy=80.00% | Precision=80.00% | Recall=100.00%
    Specificity=0.00% | F1=88.89%
  Search: N=4
    TP=0 | TN=1 | FP=0 | FN=3
    Accuracy=25.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=9
    TP=8 | TN=0 | FP=1 | FN=0
    Accuracy=88.89% | Precision=88.89% | Recall=100.00%
    Specificity=0.00% | F1=94.12%

Movement:
  Advance:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 4 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +105.40
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +39.31

Search:
  SearchTurnLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 121.96
    Mean End Distance: 150.15
  SearchTurnRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 2 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 437.20
    Mean End Distance: 192.50
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00

Ground Truth Coverage:
  Advance: Measured=4 | Proxy=1 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+11.56
  SearchTurnLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 0 | Completed: 0 | Interrupted: 0
  Attribution Coverage: 0/0
  Hit Actions: 0 | Miss Actions: 0 | Attributed Hit Rate: N/A
  Damage Dealt: 0.00 | Damage Taken: 0.00
  Damage per Matched Attempt: N/A
  Mean Start Distance: N/A | N=0
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: N/A
  Mean Duration: N/A | N=0
  Abort Reasons: None
Attack2:
  Attempts: 9 | Completed: 9 | Interrupted: 0
  Attribution Coverage: 9/9
  Hit Actions: 1 | Miss Actions: 8 | Attributed Hit Rate: 11.11%
  Damage Dealt: 20.00 | Damage Taken: 160.00
  Damage per Matched Attempt: 2.22
  Mean Start Distance: 208.59 | N=9
  Mean Hit Start Distance: 136.82
  Mean Miss Start Distance: 217.57
  Mean Duration: 2.50 sec | N=9
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 25
Overrides: 0
Override Rate: 0.00%
Dispatches: 25
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 9
  EvadeBack: 6
  Advance: 5
  SearchTurnRight: 3
  StrafeRight: 1
  SearchTurnLeft: 1

Override Counts:
========================================