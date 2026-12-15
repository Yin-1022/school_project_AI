========== Episode 1 Summary ==========
Actor actor_0 | Policy Step: 16 |  Map: castle | 
Result: Boss Loss | Steps: 56 | Duration: 229.06 sec | 
Selected Return: -10.82 | 

Reward Channels:
  High: -5.00 |   Medium: -3.80 |   Low: -2.02 | 

Actions:
  Advance: 15
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 8
  SearchTurnLeft: 3
  SearchTurnRight: 4
  EvadeBack: 5
  PatrolRight: 2
  PatrolLeft: 0
  Attack1: 6
  Attack2: 12
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 13 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 0 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 13 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 1900.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 0.00 | 
  Raw Damage:
    Boss -> Player: 0.00/ 100.00 | 
    Player -> Boss: 1900.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.0000 | 
    Damage Taken (Player -> Boss): 3.8000 | 
    Net Damage (Dealt - Taken): -3.8000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=45
    TP=33 | TN=4 | FP=5 | FN=3
    Accuracy=82.22% | Precision=86.84% | Recall=91.67%
    Specificity=44.44% | F1=89.19%
  Movement: N=20
    TP=18 | TN=0 | FP=2 | FN=0
    Accuracy=90.00% | Precision=90.00% | Recall=100.00%
    Specificity=0.00% | F1=94.74%
  Search: N=7
    TP=0 | TN=4 | FP=0 | FN=3
    Accuracy=57.14% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=18
    TP=15 | TN=0 | FP=3 | FN=0
    Accuracy=83.33% | Precision=83.33% | Recall=100.00%
    Specificity=0.00% | F1=90.91%

Movement:
  Advance:
    Attempts: 15 | Completed: 15 | Aborted: 0
    Abort Reasons: None
    Failure Signals: cantmove=5
    Closer: 8 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +164.71
  StrafeLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +615.46
  StrafeRight:
    Attempts: 8 | Completed: 4 | Aborted: 4
    Abort Reasons: actend_timeout=1, notseeplayer_rejected=3
    Failure Signals: None
    Closer: 3 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +10.17

Search:
  SearchTurnLeft:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 1 | Failed: 1
    Maintained: 1 | Lost: 0
    Reacquire Rate: 50.00%
    Mean Start Distance: 407.07
    Mean End Distance: 588.49
  SearchTurnRight:
    Attempts: 4 | Completed: 4 | Aborted: 0
    Reacquired: 2 | Failed: 0
    Maintained: 2 | Lost: 0
    Reacquire Rate: 100.00%
    Mean Start Distance: 496.26
    Mean End Distance: 353.80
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
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00

Ground Truth Coverage:
  Advance: Measured=9 | Proxy=0 | Missing=6 | Completed=15 | Proxy Mean ΔDistance=+0.00
  PatrolStepRight: Measured=0 | Proxy=0 | Missing=2 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 40
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 6 | Completed: 6 | Interrupted: 0
  Attribution Coverage: 6/6
  Hit Actions: 0 | Miss Actions: 6 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 20.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 196.65 | N=6
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 196.65
  Mean Duration: 1.93 sec | N=6
  Abort Reasons: None
Attack2:
  Attempts: 12 | Completed: 11 | Interrupted: 1
  Attribution Coverage: 12/12
  Hit Actions: 0 | Miss Actions: 11 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 1860.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 231.11 | N=12
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 223.57
  Mean Duration: 2.49 sec | N=11
  Abort Reasons: {'episode_terminal': 1}
========== Policy Evaluation ==========
Proposals: 56
Overrides: 0
Override Rate: 0.00%
Dispatches: 56
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 15
  Attack2: 12
  StrafeRight: 8
  Attack1: 6
  EvadeBack: 5
  SearchTurnRight: 4
  SearchTurnLeft: 3
  PatrolStepRight: 2
  StrafeLeft: 1

Override Counts:
========================================

========== Episode 2 Summary ==========
Actor actor_0 | Policy Step: 17 |  Map: castle | 
Result: Boss Loss | Steps: 81 | Duration: 191.84 sec | 
Selected Return: -10.30 | 

Reward Channels:
  High: -5.00 |   Medium: -2.44 |   Low: -2.86 | 

Actions:
  Advance: 19
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 12
  SearchTurnLeft: 5
  SearchTurnRight: 9
  EvadeBack: 7
  PatrolRight: 2
  PatrolLeft: 0
  Attack1: 8
  Attack2: 18
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 20 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 1 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 21 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 1200.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 20.00 | 
  Raw Damage:
    Boss -> Player: 0.00/ 100.00 | 
    Player -> Boss: 1220.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.0000 | 
    Damage Taken (Player -> Boss): 2.4400 | 
    Net Damage (Dealt - Taken): -2.4400 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=65
    TP=40 | TN=10 | FP=10 | FN=5
    Accuracy=76.92% | Precision=80.00% | Recall=88.89%
    Specificity=50.00% | F1=84.21%
  Movement: N=24
    TP=21 | TN=0 | FP=3 | FN=0
    Accuracy=87.50% | Precision=87.50% | Recall=100.00%
    Specificity=0.00% | F1=93.33%
  Search: N=15
    TP=0 | TN=10 | FP=0 | FN=5
    Accuracy=66.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=26
    TP=19 | TN=0 | FP=7 | FN=0
    Accuracy=73.08% | Precision=73.08% | Recall=100.00%
    Specificity=0.00% | F1=84.44%

Movement:
  Advance:
    Attempts: 19 | Completed: 19 | Aborted: 0
    Abort Reasons: None
    Failure Signals: cantmove=2
    Closer: 10 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +151.43
  StrafeLeft:
    Attempts: 1 | Completed: 0 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 12 | Completed: 10 | Aborted: 2
    Abort Reasons: notseeplayer_rejected=1, actend_timeout=1
    Failure Signals: None
    Closer: 8 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +124.63

Search:
  SearchTurnLeft:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Reacquired: 1 | Failed: 2
    Maintained: 0 | Lost: 2
    Reacquire Rate: 33.33%
    Mean Start Distance: 265.57
    Mean End Distance: 261.78
  SearchTurnRight:
    Attempts: 9 | Completed: 9 | Aborted: 0
    Reacquired: 2 | Failed: 4
    Maintained: 1 | Lost: 2
    Reacquire Rate: 33.33%
    Mean Start Distance: 318.56
    Mean End Distance: 266.92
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
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 201.74
    Mean End Distance: 201.74

Ground Truth Coverage:
  Advance: Measured=11 | Proxy=5 | Missing=3 | Completed=19 | Proxy Mean ΔDistance=-144.93
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=1 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=9 | Proxy=0 | Missing=0 | Completed=9 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=10 | Proxy=0 | Missing=0 | Completed=10 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 61
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 8 | Completed: 8 | Interrupted: 0
  Attribution Coverage: 8/8
  Hit Actions: 0 | Miss Actions: 8 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 20.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 393.63 | N=8
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 393.63
  Mean Duration: 1.92 sec | N=8
  Abort Reasons: None
Attack2:
  Attempts: 18 | Completed: 17 | Interrupted: 1
  Attribution Coverage: 18/18
  Hit Actions: 0 | Miss Actions: 17 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 1040.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 227.36 | N=18
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 233.01
  Mean Duration: 2.50 sec | N=17
  Abort Reasons: {'episode_terminal': 1}
========== Policy Evaluation ==========
Proposals: 81
Overrides: 0
Override Rate: 0.00%
Dispatches: 81
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 19
  Attack2: 18
  StrafeRight: 12
  SearchTurnRight: 9
  Attack1: 8
  EvadeBack: 7
  SearchTurnLeft: 5
  PatrolStepRight: 2
  StrafeLeft: 1

Override Counts:
========================================

========== Episode 3 Summary ==========
Actor actor_0 | Policy Step: 19 |  Map: castle | 
Result: Boss Loss | Steps: 184 | Duration: 394.78 sec | 
Selected Return: -13.43 | 

Reward Channels:
  High: -5.00 |   Medium: -1.96 |   Low: -6.47 | 

Actions:
  Advance: 45
  Hold: 0
  StrafeLeft: 3
  StrafeRight: 36
  SearchTurnLeft: 5
  SearchTurnRight: 16
  EvadeBack: 12
  PatrolRight: 11
  PatrolLeft: 2
  Attack1: 14
  Attack2: 40
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 28 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 1 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 29 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 960.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 20.00 | 
  Raw Damage:
    Boss -> Player: 0.00/ 100.00 | 
    Player -> Boss: 980.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.0000 | 
    Damage Taken (Player -> Boss): 1.9600 | 
    Net Damage (Dealt - Taken): -1.9600 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=140
    TP=84 | TN=12 | FP=33 | FN=11
    Accuracy=68.57% | Precision=71.79% | Recall=88.42%
    Specificity=26.67% | F1=79.25%
  Movement: N=63
    TP=47 | TN=0 | FP=16 | FN=0
    Accuracy=74.60% | Precision=74.60% | Recall=100.00%
    Specificity=0.00% | F1=85.45%
  Search: N=23
    TP=0 | TN=12 | FP=0 | FN=11
    Accuracy=52.17% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=54
    TP=37 | TN=0 | FP=17 | FN=0
    Accuracy=68.52% | Precision=68.52% | Recall=100.00%
    Specificity=0.00% | F1=81.32%

Movement:
  Advance:
    Attempts: 45 | Completed: 45 | Aborted: 0
    Abort Reasons: None
    Failure Signals: cantmove=8
    Closer: 16 | Farther: 6 | Unchanged: 0
    Mean ΔDistance: +45.15
  StrafeLeft:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +281.71
  StrafeRight:
    Attempts: 36 | Completed: 25 | Aborted: 11
    Abort Reasons: notseeplayer_rejected=7, actend_timeout=4
    Failure Signals: cantmove=1
    Closer: 23 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +159.52

Search:
  SearchTurnLeft:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Reacquired: 1 | Failed: 2
    Maintained: 2 | Lost: 0
    Reacquire Rate: 33.33%
    Mean Start Distance: 224.26
    Mean End Distance: 297.40
  SearchTurnRight:
    Attempts: 16 | Completed: 15 | Aborted: 1
    Reacquired: 5 | Failed: 3
    Maintained: 5 | Lost: 2
    Reacquire Rate: 62.50%
    Mean Start Distance: 289.74
    Mean End Distance: 335.60
  PatrolStepLeft:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 11 | Completed: 11 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 230.70
    Mean End Distance: 230.70

Ground Truth Coverage:
  Advance: Measured=22 | Proxy=12 | Missing=11 | Completed=45 | Proxy Mean ΔDistance=-50.67
  PatrolStepLeft: Measured=0 | Proxy=0 | Missing=2 | Completed=2 | Proxy Mean ΔDistance=+0.00
  PatrolStepRight: Measured=2 | Proxy=0 | Missing=9 | Completed=11 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=15 | Proxy=0 | Missing=0 | Completed=15 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=25 | Proxy=0 | Missing=0 | Completed=25 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 134
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 14 | Completed: 14 | Interrupted: 0
  Attribution Coverage: 14/14
  Hit Actions: 0 | Miss Actions: 14 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 300.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 345.26 | N=14
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 345.26
  Mean Duration: 1.92 sec | N=14
  Abort Reasons: None
Attack2:
  Attempts: 40 | Completed: 40 | Interrupted: 0
  Attribution Coverage: 40/40
  Hit Actions: 0 | Miss Actions: 40 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 460.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 254.77 | N=40
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 254.77
  Mean Duration: 2.49 sec | N=40
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 184
Overrides: 0
Override Rate: 0.00%
Dispatches: 184
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 45
  Attack2: 40
  StrafeRight: 36
  SearchTurnRight: 16
  Attack1: 14
  EvadeBack: 12
  PatrolStepRight: 11
  SearchTurnLeft: 5
  StrafeLeft: 3
  PatrolStepLeft: 2

Override Counts:
========================================