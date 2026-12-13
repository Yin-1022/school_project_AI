========== Episode 23 Summary ==========
Actor actor_0 | Policy Step: 29 |  Map: castle | 
Result: Boss Loss | Steps: 30 | Duration: 166.77 sec | 
Selected Return: -6.67 | 

Reward Channels:
  High: -5.00 |   Medium: -0.40 |   Low: -1.27 | 

Actions:
  Advance: 5
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 3
  SearchTurnLeft: 0
  SearchTurnRight: 3
  EvadeBack: 5
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 0
  Attack2: 14
=====================================
Attributed Hits:
  Boss -> Player: 3 |   Player -> Boss: 24 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 1 | 

Raw UE Hit Events:
  Boss -> Player: 3 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 60.00 | 
    Player -> Boss: 480.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 20.00 | 
  Raw Damage:
    Boss -> Player: 60.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.6000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.4000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=24
    TP=20 | TN=1 | FP=1 | FN=2
    Accuracy=87.50% | Precision=95.24% | Recall=90.91%
    Specificity=50.00% | F1=93.02%
  Movement: N=7
    TP=7 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=3
    TP=0 | TN=1 | FP=0 | FN=2
    Accuracy=33.33% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=14
    TP=13 | TN=0 | FP=1 | FN=0
    Accuracy=92.86% | Precision=92.86% | Recall=100.00%
    Specificity=0.00% | F1=96.30%

Movement:
  Advance:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +34.96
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
    Closer: 3 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +116.94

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
    Reacquired: 0 | Failed: 1
    Maintained: 1 | Lost: 1
    Reacquire Rate: 0.00%
    Mean Start Distance: 574.65
    Mean End Distance: 441.23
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
  Advance: Measured=4 | Proxy=1 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+471.09
  SearchTurnRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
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
  Attempts: 14 | Completed: 14 | Interrupted: 0
  Attribution Coverage: 14/14
  Hit Actions: 3 | Miss Actions: 11 | Attributed Hit Rate: 21.43%
  Damage Dealt: 60.00 | Damage Taken: 280.00
  Damage per Matched Attempt: 4.29
  Mean Start Distance: 286.37 | N=14
  Mean Hit Start Distance: 135.28
  Mean Miss Start Distance: 327.58
  Mean Duration: 2.50 sec | N=14
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 30
Overrides: 0
Override Rate: 0.00%
Dispatches: 30
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 14
  Advance: 5
  EvadeBack: 5
  SearchTurnRight: 3
  StrafeRight: 3

Override Counts:
========================================

========== Episode 24 Summary ==========
Actor actor_0 | Policy Step: 29 |  Map: castle | 
Result: Boss Loss | Steps: 25 | Duration: 62.30 sec | 
Selected Return: -7.03 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -1.43 | 

Actions:
  Advance: 4
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 1
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 3
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 2
  Attack2: 14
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
  Overall: N=21
    TP=16 | TN=0 | FP=4 | FN=1
    Accuracy=76.19% | Precision=80.00% | Recall=94.12%
    Specificity=0.00% | F1=86.49%
  Movement: N=4
    TP=3 | TN=0 | FP=1 | FN=0
    Accuracy=75.00% | Precision=75.00% | Recall=100.00%
    Specificity=0.00% | F1=85.71%
  Search: N=1
    TP=0 | TN=0 | FP=0 | FN=1
    Accuracy=0.00% | Precision=N/A | Recall=0.00%
    Specificity=N/A | F1=0.00%
  Attack: N=16
    TP=13 | TN=0 | FP=3 | FN=0
    Accuracy=81.25% | Precision=81.25% | Recall=100.00%
    Specificity=0.00% | F1=89.66%

Movement:
  Advance:
    Attempts: 4 | Completed: 4 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: -80.45
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 1 | Completed: 0 | Aborted: 1
    Abort Reasons: episode_terminal=1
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
    Mean Start Distance: 1356.97
    Mean End Distance: 1336.00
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
  Advance: Measured=3 | Proxy=1 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+272.36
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
  Hit Actions: 0 | Miss Actions: 2 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 40.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 166.93 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 166.93
  Mean Duration: 2.09 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 14 | Completed: 14 | Interrupted: 0
  Attribution Coverage: 14/14
  Hit Actions: 2 | Miss Actions: 12 | Attributed Hit Rate: 14.29%
  Damage Dealt: 40.00 | Damage Taken: 300.00
  Damage per Matched Attempt: 2.86
  Mean Start Distance: 291.88 | N=14
  Mean Hit Start Distance: 169.01
  Mean Miss Start Distance: 312.36
  Mean Duration: 2.49 sec | N=14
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
  Attack2: 14
  Advance: 4
  EvadeBack: 3
  Attack1: 2
  SearchTurnRight: 1
  StrafeRight: 1

Override Counts:
========================================

(第25場的紀錄不小心被我關掉了沒保存到=_=)

========== Episode 26 Summary ==========
Actor actor_0 | Policy Step: 31 |  Map: castle | 
Result: Boss Loss | Steps: 35 | Duration: 97.25 sec | 
Selected Return: -6.66 | 

Reward Channels:
  High: -5.00 |   Medium: -0.40 |   Low: -1.26 | 

Actions:
  Advance: 8
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 1
  SearchTurnLeft: 0
  SearchTurnRight: 7
  EvadeBack: 4
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 1
  Attack2: 13
=====================================
Attributed Hits:
  Boss -> Player: 3 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 3 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 60.00 | 
    Player -> Boss: 460.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 40.00 | 
  Raw Damage:
    Boss -> Player: 60.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.6000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.4000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=26
    TP=16 | TN=5 | FP=3 | FN=2
    Accuracy=80.77% | Precision=84.21% | Recall=88.89%
    Specificity=62.50% | F1=86.49%
  Movement: N=5
    TP=5 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=7
    TP=0 | TN=5 | FP=0 | FN=2
    Accuracy=71.43% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=14
    TP=11 | TN=0 | FP=3 | FN=0
    Accuracy=78.57% | Precision=78.57% | Recall=100.00%
    Specificity=0.00% | F1=88.00%

Movement:
  Advance:
    Attempts: 8 | Completed: 8 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +42.72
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
    Mean ΔDistance: +365.06

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 7 | Completed: 6 | Aborted: 1
    Reacquired: 0 | Failed: 5
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 142.63
    Mean End Distance: 175.72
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
    Mean Start Distance: 912.40
    Mean End Distance: 579.54

Ground Truth Coverage:
  Advance: Measured=4 | Proxy=4 | Missing=0 | Completed=8 | Proxy Mean ΔDistance=+122.05
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=6 | Proxy=0 | Missing=0 | Completed=6 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00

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
  Damage Dealt: 0.00 | Damage Taken: 20.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 72.04 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 72.04
  Mean Duration: 1.94 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 13 | Completed: 13 | Interrupted: 0
  Attribution Coverage: 13/13
  Hit Actions: 3 | Miss Actions: 10 | Attributed Hit Rate: 23.08%
  Damage Dealt: 60.00 | Damage Taken: 180.00
  Damage per Matched Attempt: 4.62
  Mean Start Distance: 285.81 | N=13
  Mean Hit Start Distance: 177.92
  Mean Miss Start Distance: 318.18
  Mean Duration: 2.49 sec | N=13
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 35
Overrides: 0
Override Rate: 0.00%
Dispatches: 35
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 13
  Advance: 8
  SearchTurnRight: 7
  EvadeBack: 4
  PatrolStepRight: 1
  StrafeRight: 1
  Attack1: 1

Override Counts:
========================================

========== Episode 27 Summary ==========
Actor actor_0 | Policy Step: 32 |  Map: castle | 
Result: Boss Loss | Steps: 42 | Duration: 85.95 sec | 
Selected Return: -7.33 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -1.53 | 

Actions:
  Advance: 10
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 4
  SearchTurnLeft: 0
  SearchTurnRight: 8
  EvadeBack: 1
  PatrolRight: 4
  PatrolLeft: 0
  Attack1: 1
  Attack2: 14
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 20 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 5 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 20.00 | 
    Player -> Boss: 400.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 100.00 | 
  Raw Damage:
    Boss -> Player: 20.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.2000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.8000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=33
    TP=13 | TN=11 | FP=8 | FN=1
    Accuracy=72.73% | Precision=61.90% | Recall=92.86%
    Specificity=57.89% | F1=74.29%
  Movement: N=6
    TP=4 | TN=0 | FP=2 | FN=0
    Accuracy=66.67% | Precision=66.67% | Recall=100.00%
    Specificity=0.00% | F1=80.00%
  Search: N=12
    TP=0 | TN=11 | FP=0 | FN=1
    Accuracy=91.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=15
    TP=9 | TN=0 | FP=6 | FN=0
    Accuracy=60.00% | Precision=60.00% | Recall=100.00%
    Specificity=0.00% | F1=75.00%

Movement:
  Advance:
    Attempts: 10 | Completed: 10 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: +7.43
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 4 | Completed: 1 | Aborted: 3
    Abort Reasons: notseeplayer_rejected=3
    Failure Signals: None
    Closer: 0 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -144.29

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 8 | Completed: 8 | Aborted: 0
    Reacquired: 3 | Failed: 4
    Maintained: 1 | Lost: 0
    Reacquire Rate: 42.86%
    Mean Start Distance: 241.56
    Mean End Distance: 246.85
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 4 | Completed: 4 | Aborted: 0
    Reacquired: 0 | Failed: 4
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 316.08
    Mean End Distance: 264.38

Ground Truth Coverage:
  Advance: Measured=5 | Proxy=4 | Missing=1 | Completed=10 | Proxy Mean ΔDistance=-12.93
  PatrolStepRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=8 | Proxy=0 | Missing=0 | Completed=8 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 590.49 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 590.49
  Mean Duration: 1.92 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 14 | Completed: 13 | Interrupted: 1
  Attribution Coverage: 14/14
  Hit Actions: 1 | Miss Actions: 12 | Attributed Hit Rate: 7.69%
  Damage Dealt: 20.00 | Damage Taken: 220.00
  Damage per Matched Attempt: 1.43
  Mean Start Distance: 223.08 | N=14
  Mean Hit Start Distance: 305.68
  Mean Miss Start Distance: 215.51
  Mean Duration: 2.50 sec | N=13
  Abort Reasons: {'episode_terminal': 1}
========== Policy Evaluation ==========
Proposals: 42
Overrides: 0
Override Rate: 0.00%
Dispatches: 42
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 14
  Advance: 10
  SearchTurnRight: 8
  StrafeRight: 4
  PatrolStepRight: 4
  EvadeBack: 1
  Attack1: 1

Override Counts:
========================================

========== Episode 28 Summary ==========
Actor actor_0 | Policy Step: 33 |  Map: castle | 
Result: Boss Loss | Steps: 26 | Duration: 81.75 sec | 
Selected Return: -6.73 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.93 | 

Actions:
  Advance: 8
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 0
  SearchTurnLeft: 1
  SearchTurnRight: 3
  EvadeBack: 5
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 2
  Attack2: 7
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
  Overall: N=19
    TP=13 | TN=2 | FP=2 | FN=2
    Accuracy=78.95% | Precision=86.67% | Recall=86.67%
    Specificity=50.00% | F1=86.67%
  Movement: N=6
    TP=6 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=4
    TP=0 | TN=2 | FP=0 | FN=2
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=9
    TP=7 | TN=0 | FP=2 | FN=0
    Accuracy=77.78% | Precision=77.78% | Recall=100.00%
    Specificity=0.00% | F1=87.50%

Movement:
  Advance:
    Attempts: 8 | Completed: 8 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 4 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +37.72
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
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 1
    Reacquire Rate: 0.00%
    Mean Start Distance: 135.82
    Mean End Distance: 109.50
  SearchTurnRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 1 | Failed: 1
    Maintained: 1 | Lost: 0
    Reacquire Rate: 50.00%
    Mean Start Distance: 430.07
    Mean End Distance: 233.20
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
  Advance: Measured=6 | Proxy=2 | Missing=0 | Completed=8 | Proxy Mean ΔDistance=-107.23
  SearchTurnLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 259.84 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 259.84
  Mean Duration: 1.94 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 7 | Completed: 7 | Interrupted: 0
  Attribution Coverage: 7/7
  Hit Actions: 1 | Miss Actions: 6 | Attributed Hit Rate: 14.29%
  Damage Dealt: 20.00 | Damage Taken: 140.00
  Damage per Matched Attempt: 2.86
  Mean Start Distance: 213.32 | N=7
  Mean Hit Start Distance: 98.08
  Mean Miss Start Distance: 232.53
  Mean Duration: 2.50 sec | N=7
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 26
Overrides: 0
Override Rate: 0.00%
Dispatches: 26
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 8
  Attack2: 7
  EvadeBack: 5
  SearchTurnRight: 3
  Attack1: 2
  SearchTurnLeft: 1

Override Counts:
========================================

========== Episode 29 Summary ==========
Actor actor_0 | Policy Step: 33 |  Map: castle | 
Result: Boss Loss | Steps: 33 | Duration: 76.31 sec | 
Selected Return: -7.38 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -1.58 | 

Actions:
  Advance: 5
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 7
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 4
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 2
  Attack2: 14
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
  Overall: N=29
    TP=25 | TN=0 | FP=3 | FN=1
    Accuracy=86.21% | Precision=89.29% | Recall=96.15%
    Specificity=0.00% | F1=92.59%
  Movement: N=12
    TP=12 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=1
    TP=0 | TN=0 | FP=0 | FN=1
    Accuracy=0.00% | Precision=N/A | Recall=0.00%
    Specificity=N/A | F1=0.00%
  Attack: N=16
    TP=13 | TN=0 | FP=3 | FN=0
    Accuracy=81.25% | Precision=81.25% | Recall=100.00%
    Specificity=0.00% | F1=89.66%

Movement:
  Advance:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 4 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +49.22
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
    Closer: 6 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +117.28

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
    Mean Start Distance: 830.71
    Mean End Distance: 133.01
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
  Advance: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=7 | Proxy=0 | Missing=0 | Completed=7 | Proxy Mean ΔDistance=+0.00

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
  Damage Dealt: 0.00 | Damage Taken: 20.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 162.90 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 162.90
  Mean Duration: 1.92 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 14 | Completed: 14 | Interrupted: 0
  Attribution Coverage: 14/14
  Hit Actions: 1 | Miss Actions: 13 | Attributed Hit Rate: 7.14%
  Damage Dealt: 20.00 | Damage Taken: 260.00
  Damage per Matched Attempt: 1.43
  Mean Start Distance: 268.82 | N=14
  Mean Hit Start Distance: 153.00
  Mean Miss Start Distance: 277.73
  Mean Duration: 2.49 sec | N=14
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 33
Overrides: 0
Override Rate: 0.00%
Dispatches: 33
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 14
  StrafeRight: 7
  Advance: 5
  EvadeBack: 4
  Attack1: 2
  SearchTurnRight: 1

Override Counts:
========================================

========== Episode 30 Summary ==========
Actor actor_0 | Policy Step: 34 |  Map: castle | 
Result: Boss Loss | Steps: 26 | Duration: 67.03 sec | 
Selected Return: -7.33 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -1.33 | 

Actions:
  Advance: 8
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 1
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 1
  PatrolRight: 2
  PatrolLeft: 0
  Attack1: 2
  Attack2: 10
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 19 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 6 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 380.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 120.00 | 
  Raw Damage:
    Boss -> Player: 0.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.0000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -1.0000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=20
    TP=12 | TN=2 | FP=4 | FN=2
    Accuracy=70.00% | Precision=75.00% | Recall=85.71%
    Specificity=33.33% | F1=80.00%
  Movement: N=4
    TP=3 | TN=0 | FP=1 | FN=0
    Accuracy=75.00% | Precision=75.00% | Recall=100.00%
    Specificity=0.00% | F1=85.71%
  Search: N=4
    TP=0 | TN=2 | FP=0 | FN=2
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=12
    TP=9 | TN=0 | FP=3 | FN=0
    Accuracy=75.00% | Precision=75.00% | Recall=100.00%
    Specificity=0.00% | F1=85.71%

Movement:
  Advance:
    Attempts: 8 | Completed: 8 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +54.54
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
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 0 | Lost: 1
    Reacquire Rate: 0.00%
    Mean Start Distance: 206.82
    Mean End Distance: 186.04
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
    Mean Start Distance: 208.38
    Mean End Distance: 138.29

Ground Truth Coverage:
  Advance: Measured=4 | Proxy=3 | Missing=1 | Completed=8 | Proxy Mean ΔDistance=-66.43
  PatrolStepRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 279.76 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 279.76
  Mean Duration: 1.93 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 10 | Completed: 10 | Interrupted: 0
  Attribution Coverage: 10/10
  Hit Actions: 0 | Miss Actions: 10 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 260.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 239.54 | N=10
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 239.54
  Mean Duration: 2.50 sec | N=10
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 26
Overrides: 0
Override Rate: 0.00%
Dispatches: 26
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 10
  Advance: 8
  PatrolStepRight: 2
  Attack1: 2
  SearchTurnRight: 2
  EvadeBack: 1
  StrafeRight: 1

Override Counts:
========================================