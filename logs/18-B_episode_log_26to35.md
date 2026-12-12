========== Episode 34 Summary ==========
Actor actor_0 | Policy Step: 25 |  Map: castle | 
Result: Boss Loss | Steps: 19 | Duration: 49.17 sec | 
Selected Return: -5.98 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -0.38 | 

Actions:
  Advance: 3
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 1
  SearchTurnLeft: 0
  SearchTurnRight: 3
  EvadeBack: 2
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 1
  Attack2: 9
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 1 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 24 |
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
  Overall: N=16
    TP=10 | TN=2 | FP=3 | FN=1
    Accuracy=75.00% | Precision=76.92% | Recall=90.91%
    Specificity=40.00% | F1=83.33%
  Movement: N=3
    TP=3 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=3
    TP=0 | TN=2 | FP=0 | FN=1
    Accuracy=66.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=10
    TP=7 | TN=0 | FP=3 | FN=0
    Accuracy=70.00% | Precision=70.00% | Recall=100.00%
    Specificity=0.00% | F1=82.35%

Movement:
  Advance:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +45.10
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
    Closer: 0 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -19.48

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
    Mean Start Distance: 278.48
    Mean End Distance: 191.32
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
  Advance: Measured=2 | Proxy=1 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+34.22
  SearchTurnRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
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
  Mean Start Distance: 236.11 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 236.11
  Mean Duration: 1.94 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 9 | Completed: 8 | Interrupted: 1
  Attribution Coverage: 9/9
  Hit Actions: 2 | Miss Actions: 6 | Attributed Hit Rate: 25.00%
  Damage Dealt: 40.00 | Damage Taken: 320.00
  Damage per Matched Attempt: 4.44
  Mean Start Distance: 217.37 | N=9
  Mean Hit Start Distance: 70.69
  Mean Miss Start Distance: 290.96
  Mean Duration: 2.49 sec | N=8
  Abort Reasons: {'episode_terminal': 1}
========================================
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
  SearchTurnRight: 3
  Advance: 3
  EvadeBack: 2
  StrafeRight: 1
  Attack1: 1

Override Counts:
========================================

========== Episode 35 Summary ==========
Actor actor_0 | Policy Step: 25 |  Map: castle | 
Result: Boss Loss | Steps: 29 | Duration: 58.38 sec | 
Selected Return: -6.52 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.52 | 

Actions:
  Advance: 10
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 0
  SearchTurnLeft: 0
  SearchTurnRight: 5
  EvadeBack: 3
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 1
  Attack2: 9
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 21 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 23 |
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
  Overall: N=23
    TP=12 | TN=2 | FP=5 | FN=4
    Accuracy=60.87% | Precision=70.59% | Recall=75.00%
    Specificity=28.57% | F1=72.73%
  Movement: N=7
    TP=4 | TN=0 | FP=3 | FN=0
    Accuracy=57.14% | Precision=57.14% | Recall=100.00%
    Specificity=0.00% | F1=72.73%
  Search: N=6
    TP=0 | TN=2 | FP=0 | FN=4
    Accuracy=33.33% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=10
    TP=8 | TN=0 | FP=2 | FN=0
    Accuracy=80.00% | Precision=80.00% | Recall=100.00%
    Specificity=0.00% | F1=88.89%

Movement:
  Advance:
    Attempts: 10 | Completed: 10 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 5 | Unchanged: 0
    Mean ΔDistance: -70.54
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
    Attempts: 5 | Completed: 5 | Aborted: 0
    Reacquired: 1 | Failed: 1
    Maintained: 3 | Lost: 0
    Reacquire Rate: 50.00%
    Mean Start Distance: 715.96
    Mean End Distance: 530.15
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
    Mean Start Distance: 84.18
    Mean End Distance: 69.27

Ground Truth Coverage:
  Advance: Measured=7 | Proxy=3 | Missing=0 | Completed=10 | Proxy Mean ΔDistance=-185.70
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 712.13 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 712.13
  Mean Duration: 1.89 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 9 | Completed: 8 | Interrupted: 1
  Attribution Coverage: 9/9
  Hit Actions: 0 | Miss Actions: 8 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 220.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 345.32 | N=9
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 311.30
  Mean Duration: 2.52 sec | N=8
  Abort Reasons: {'episode_terminal': 1}
========== Policy Evaluation ==========
Proposals: 29
Overrides: 0
Override Rate: 0.00%
Dispatches: 29
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 10
  Attack2: 9
  SearchTurnRight: 5
  EvadeBack: 3
  PatrolStepRight: 1
  Attack1: 1

Override Counts:
========================================
筆記: 這場不斷亂丟attack2 =_=

========== Episode 36 Summary ==========
Actor actor_0 | Policy Step: 26 |  Map: castle | 
Result: Boss Loss | Steps: 29 | Duration: 70.03 sec | 
Selected Return: -6.50 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.50 | 

Actions:
  Advance: 11
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 0
  SearchTurnLeft: 0
  SearchTurnRight: 5
  EvadeBack: 2
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 2
  Attack2: 8
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 22 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 24 |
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
  Overall: N=21
    TP=11 | TN=3 | FP=4 | FN=3
    Accuracy=66.67% | Precision=73.33% | Recall=78.57%
    Specificity=42.86% | F1=75.86%
  Movement: N=5
    TP=3 | TN=0 | FP=2 | FN=0
    Accuracy=60.00% | Precision=60.00% | Recall=100.00%
    Specificity=0.00% | F1=75.00%
  Search: N=6
    TP=0 | TN=3 | FP=0 | FN=3
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=10
    TP=8 | TN=0 | FP=2 | FN=0
    Accuracy=80.00% | Precision=80.00% | Recall=100.00%
    Specificity=0.00% | F1=88.89%

Movement:
  Advance:
    Attempts: 11 | Completed: 11 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: +4.27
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
    Attempts: 5 | Completed: 5 | Aborted: 0
    Reacquired: 2 | Failed: 1
    Maintained: 1 | Lost: 1
    Reacquire Rate: 66.67%
    Mean Start Distance: 440.59
    Mean End Distance: 223.51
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
    Maintained: 0 | Lost: 1
    Reacquire Rate: 0.00%
    Mean Start Distance: 670.16
    Mean End Distance: 116.37

Ground Truth Coverage:
  Advance: Measured=5 | Proxy=6 | Missing=0 | Completed=11 | Proxy Mean ΔDistance=-165.99
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 320.90 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 320.90
  Mean Duration: 1.92 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 8 | Completed: 7 | Interrupted: 1
  Attribution Coverage: 8/8
  Hit Actions: 0 | Miss Actions: 7 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 200.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 418.15 | N=8
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 420.40
  Mean Duration: 2.50 sec | N=7
  Abort Reasons: {'episode_terminal': 1}
========== Policy Evaluation ==========
Proposals: 29
Overrides: 0
Override Rate: 0.00%
Dispatches: 29
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 11
  Attack2: 8
  SearchTurnRight: 5
  EvadeBack: 2
  Attack1: 2
  PatrolStepRight: 1

Override Counts:
========================================

========== Episode 37 Summary ==========
Actor actor_0 | Policy Step: 27 |  Map: castle | 
Result: Boss Loss | Steps: 32 | Duration: 69.12 sec | 
Selected Return: -6.68 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.68 | 

Actions:
  Advance: 13
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 0
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 2
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 3
  Attack2: 12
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
  Overall: N=22
    TP=11 | TN=1 | FP=9 | FN=1
    Accuracy=54.55% | Precision=55.00% | Recall=91.67%
    Specificity=10.00% | F1=68.75%
  Movement: N=5
    TP=4 | TN=0 | FP=1 | FN=0
    Accuracy=80.00% | Precision=80.00% | Recall=100.00%
    Specificity=0.00% | F1=88.89%
  Search: N=2
    TP=0 | TN=1 | FP=0 | FN=1
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=15
    TP=7 | TN=0 | FP=8 | FN=0
    Accuracy=46.67% | Precision=46.67% | Recall=100.00%
    Specificity=0.00% | F1=63.64%

Movement:
  Advance:
    Attempts: 13 | Completed: 13 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +12.26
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
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 1 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 100.00%
    Mean Start Distance: 530.91
    Mean End Distance: 213.38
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
  Advance: Measured=5 | Proxy=8 | Missing=0 | Completed=13 | Proxy Mean ΔDistance=-71.58
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 294.81 | N=3
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 294.81
  Mean Duration: 1.92 sec | N=3
  Abort Reasons: None
Attack2:
  Attempts: 12 | Completed: 11 | Interrupted: 1
  Attribution Coverage: 12/12
  Hit Actions: 0 | Miss Actions: 11 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 260.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 307.09 | N=12
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 294.63
  Mean Duration: 2.48 sec | N=11
  Abort Reasons: {'episode_terminal': 1}
========== Policy Evaluation ==========
Proposals: 32
Overrides: 0
Override Rate: 0.00%
Dispatches: 32
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 13
  Attack2: 12
  Attack1: 3
  SearchTurnRight: 2
  EvadeBack: 2

Override Counts:
========================================
筆記: 這場甚至有連續六七個attack2

========== Episode 38 Summary ==========
Actor actor_0 | Policy Step: 28 |  Map: castle | 
Result: Boss Loss | Steps: 44 | Duration: 99.19 sec | 
Selected Return: -7.13 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -1.13 | 

Actions:
  Advance: 14
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 3
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 2
  PatrolRight: 2
  PatrolLeft: 0
  Attack1: 4
  Attack2: 17
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 25 |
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
  Overall: N=34
    TP=29 | TN=2 | FP=1 | FN=2
    Accuracy=91.18% | Precision=96.67% | Recall=93.55%
    Specificity=66.67% | F1=95.08%
  Movement: N=9
    TP=9 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=4
    TP=0 | TN=2 | FP=0 | FN=2
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=21
    TP=20 | TN=0 | FP=1 | FN=0
    Accuracy=95.24% | Precision=95.24% | Recall=100.00%
    Specificity=0.00% | F1=97.56%

Movement:
  Advance:
    Attempts: 14 | Completed: 14 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 7 | Unchanged: 0
    Mean ΔDistance: -50.55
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
    Closer: 2 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +167.63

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
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 561.14
    Mean End Distance: 221.10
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
    Mean Start Distance: 188.35
    Mean End Distance: 179.12

Ground Truth Coverage:
  Advance: Measured=7 | Proxy=6 | Missing=1 | Completed=14 | Proxy Mean ΔDistance=+74.99
  PatrolStepRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 204.61 | N=4
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 204.61
  Mean Duration: 1.94 sec | N=4
  Abort Reasons: None
Attack2:
  Attempts: 17 | Completed: 17 | Interrupted: 0
  Attribution Coverage: 17/17
  Hit Actions: 0 | Miss Actions: 17 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 380.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 295.85 | N=17
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 295.85
  Mean Duration: 2.49 sec | N=17
  Abort Reasons: None

========== Policy Evaluation ==========
Proposals: 44
Overrides: 0
Override Rate: 0.00%
Dispatches: 44
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 17
  Advance: 14
  Attack1: 4
  StrafeRight: 3
  SearchTurnRight: 2
  EvadeBack: 2
  PatrolStepRight: 2

Override Counts:
========================================
筆記: 這場開場我稍微放慢進攻速度，一次攻擊機會只打一下而非連續兩三下

========== Episode 39 Summary ==========
Actor actor_0 | Policy Step: 29 |  Map: castle | 
Result: Boss Loss | Steps: 50 | Duration: 98.34 sec | 
Selected Return: -6.97 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.97 | 

Actions:
  Advance: 17
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 5
  SearchTurnLeft: 1
  SearchTurnRight: 3
  EvadeBack: 3
  PatrolRight: 2
  PatrolLeft: 0
  Attack1: 1
  Attack2: 18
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
  Overall: N=41
    TP=31 | TN=3 | FP=4 | FN=3
    Accuracy=82.93% | Precision=88.57% | Recall=91.18%
    Specificity=42.86% | F1=89.86%
  Movement: N=16
    TP=16 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=6
    TP=0 | TN=3 | FP=0 | FN=3
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=19
    TP=15 | TN=0 | FP=4 | FN=0
    Accuracy=78.95% | Precision=78.95% | Recall=100.00%
    Specificity=0.00% | F1=88.24%

Movement:
  Advance:
    Attempts: 17 | Completed: 17 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 9 | Unchanged: 0
    Mean ΔDistance: -72.07
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 4 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +162.09

Search:
  SearchTurnLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 1 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 100.00%
    Mean Start Distance: 343.13
    Mean End Distance: 209.83
  SearchTurnRight:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 0 | Lost: 2
    Reacquire Rate: 0.00%
    Mean Start Distance: 310.36
    Mean End Distance: 173.48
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
    Maintained: 1 | Lost: 0
    Reacquire Rate: 100.00%
    Mean Start Distance: 639.99
    Mean End Distance: 493.04

Ground Truth Coverage:
  Advance: Measured=11 | Proxy=6 | Missing=0 | Completed=17 | Proxy Mean ΔDistance=-19.10
  PatrolStepRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 373.95 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 373.95
  Mean Duration: 1.89 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 18 | Completed: 17 | Interrupted: 1
  Attribution Coverage: 18/18
  Hit Actions: 0 | Miss Actions: 17 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 340.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 327.38 | N=18
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 324.36
  Mean Duration: 2.49 sec | N=17
  Abort Reasons: {'episode_terminal': 1}

========== Policy Evaluation ==========
Proposals: 50
Overrides: 0
Override Rate: 0.00%
Dispatches: 50
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 18
  Advance: 17
  StrafeRight: 5
  EvadeBack: 3
  SearchTurnRight: 3
  PatrolStepRight: 2
  SearchTurnLeft: 1
  Attack1: 1

Override Counts:
========================================

========== Episode 40 Summary ==========
Actor actor_0 | Policy Step: 30 |  Map: castle | 
Result: Boss Loss | Steps: 38 | Duration: 66.52 sec | 
Selected Return: -6.67 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.67 | 

Actions:
  Advance: 16
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 1
  SearchTurnLeft: 0
  SearchTurnRight: 8
  EvadeBack: 0
  PatrolRight: 2
  PatrolLeft: 0
  Attack1: 2
  Attack2: 9
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 20 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 4 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 24 |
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
  Overall: N=27
    TP=6 | TN=6 | FP=11 | FN=4
    Accuracy=44.44% | Precision=35.29% | Recall=60.00%
    Specificity=35.29% | F1=44.44%
  Movement: N=6
    TP=3 | TN=0 | FP=3 | FN=0
    Accuracy=50.00% | Precision=50.00% | Recall=100.00%
    Specificity=0.00% | F1=66.67%
  Search: N=10
    TP=0 | TN=6 | FP=0 | FN=4
    Accuracy=60.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=11
    TP=3 | TN=0 | FP=8 | FN=0
    Accuracy=27.27% | Precision=27.27% | Recall=100.00%
    Specificity=0.00% | F1=42.86%

Movement:
  Advance:
    Attempts: 16 | Completed: 16 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 5 | Unchanged: 0
    Mean ΔDistance: -48.95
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
    Attempts: 8 | Completed: 8 | Aborted: 0
    Reacquired: 2 | Failed: 3
    Maintained: 1 | Lost: 2
    Reacquire Rate: 40.00%
    Mean Start Distance: 318.86
    Mean End Distance: 181.33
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
    Mean Start Distance: 194.75
    Mean End Distance: 253.89

Ground Truth Coverage:
  Advance: Measured=6 | Proxy=9 | Missing=1 | Completed=16 | Proxy Mean ΔDistance=-94.97
  PatrolStepRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=8 | Proxy=0 | Missing=0 | Completed=8 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 173.77 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 173.77
  Mean Duration: 1.92 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 9 | Completed: 9 | Interrupted: 0
  Attribution Coverage: 9/9
  Hit Actions: 0 | Miss Actions: 9 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 180.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 281.03 | N=9
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 281.03
  Mean Duration: 2.47 sec | N=9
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
  Advance: 16
  Attack2: 9
  SearchTurnRight: 8
  PatrolStepRight: 2
  Attack1: 2
  StrafeRight: 1

Override Counts:
========================================

========== Episode 41 Summary ==========
Actor actor_0 | Policy Step: 31 |  Map: castle | 
Result: Boss Loss | Steps: 50 | Duration: 89.84 sec | 
Selected Return: -6.93 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.93 | 

Actions:
  Advance: 24
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 1
  SearchTurnLeft: 0
  SearchTurnRight: 4
  EvadeBack: 1
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 4
  Attack2: 16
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
  Overall: N=38
    TP=18 | TN=2 | FP=16 | FN=2
    Accuracy=52.63% | Precision=52.94% | Recall=90.00%
    Specificity=11.11% | F1=66.67%
  Movement: N=14
    TP=10 | TN=0 | FP=4 | FN=0
    Accuracy=71.43% | Precision=71.43% | Recall=100.00%
    Specificity=0.00% | F1=83.33%
  Search: N=4
    TP=0 | TN=2 | FP=0 | FN=2
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=20
    TP=8 | TN=0 | FP=12 | FN=0
    Accuracy=40.00% | Precision=40.00% | Recall=100.00%
    Specificity=0.00% | F1=57.14%

Movement:
  Advance:
    Attempts: 24 | Completed: 24 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 6 | Farther: 7 | Unchanged: 0
    Mean ΔDistance: -15.05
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
    Closer: 0 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -33.61

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 4 | Completed: 4 | Aborted: 0
    Reacquired: 1 | Failed: 1
    Maintained: 2 | Lost: 0
    Reacquire Rate: 50.00%
    Mean Start Distance: 536.51
    Mean End Distance: 408.24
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
  Advance: Measured=13 | Proxy=11 | Missing=0 | Completed=24 | Proxy Mean ΔDistance=+22.58
  SearchTurnRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 214.69 | N=4
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 214.69
  Mean Duration: 1.93 sec | N=4
  Abort Reasons: None
Attack2:
  Attempts: 16 | Completed: 15 | Interrupted: 1
  Attribution Coverage: 16/16
  Hit Actions: 0 | Miss Actions: 15 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 260.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 234.30 | N=16
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 229.61
  Mean Duration: 2.48 sec | N=15
  Abort Reasons: {'episode_terminal': 1}

========== Policy Evaluation ==========
Proposals: 50
Overrides: 0
Override Rate: 0.00%
Dispatches: 50
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 24
  Attack2: 16
  SearchTurnRight: 4
  Attack1: 4
  EvadeBack: 1
  StrafeRight: 1

Override Counts:
========================================

========== Episode 42 Summary ==========
Actor actor_0 | Policy Step: 32 |  Map: castle | 
Result: Boss Loss | Steps: 25 | Duration: 63.64 sec | 
Selected Return: -6.68 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.68 | 

Actions:
  Advance: 6
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 0
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 1
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 1
  Attack2: 14
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 25 |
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
  Overall: N=21
    TP=12 | TN=1 | FP=6 | FN=2
    Accuracy=61.90% | Precision=66.67% | Recall=85.71%
    Specificity=14.29% | F1=75.00%
  Movement: N=4
    TP=2 | TN=0 | FP=2 | FN=0
    Accuracy=50.00% | Precision=50.00% | Recall=100.00%
    Specificity=0.00% | F1=66.67%
  Search: N=3
    TP=0 | TN=1 | FP=0 | FN=2
    Accuracy=33.33% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=14
    TP=10 | TN=0 | FP=4 | FN=0
    Accuracy=71.43% | Precision=71.43% | Recall=100.00%
    Specificity=0.00% | F1=83.33%

Movement:
  Advance:
    Attempts: 6 | Completed: 6 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: -22.31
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
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 2 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 308.95
    Mean End Distance: 290.77
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 69.31
    Mean End Distance: 166.29

Ground Truth Coverage:
  Advance: Measured=4 | Proxy=2 | Missing=0 | Completed=6 | Proxy Mean ΔDistance=+13.68
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 199.29 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 199.29
  Mean Duration: 1.91 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 14 | Completed: 13 | Interrupted: 1
  Attribution Coverage: 14/14
  Hit Actions: 0 | Miss Actions: 13 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 380.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 278.41 | N=13
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 278.41
  Mean Duration: 2.48 sec | N=13
  Abort Reasons: {'episode_terminal': 1}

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
  Advance: 6
  SearchTurnRight: 2
  PatrolStepRight: 1
  Attack1: 1
  EvadeBack: 1

Override Counts:
========================================

========== Episode 43 Summary ==========
Actor actor_0 | Policy Step: 33 |  Map: castle | 
Result: Boss Loss | Steps: 31 | Duration: 160.50 sec | 
Selected Return: -6.72 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.72 | 

Actions:
  Advance: 10
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 0
  SearchTurnLeft: 0
  SearchTurnRight: 4
  EvadeBack: 1
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 2
  Attack2: 13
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
  Overall: N=28
    TP=19 | TN=3 | FP=4 | FN=2
    Accuracy=78.57% | Precision=82.61% | Recall=90.48%
    Specificity=42.86% | F1=86.36%
  Movement: N=8
    TP=6 | TN=0 | FP=2 | FN=0
    Accuracy=75.00% | Precision=75.00% | Recall=100.00%
    Specificity=0.00% | F1=85.71%
  Search: N=5
    TP=0 | TN=3 | FP=0 | FN=2
    Accuracy=60.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=15
    TP=13 | TN=0 | FP=2 | FN=0
    Accuracy=86.67% | Precision=86.67% | Recall=100.00%
    Specificity=0.00% | F1=92.86%

Movement:
  Advance:
    Attempts: 10 | Completed: 10 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 4 | Farther: 4 | Unchanged: 0
    Mean ΔDistance: -6.56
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
    Attempts: 4 | Completed: 4 | Aborted: 0
    Reacquired: 0 | Failed: 3
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 231.84
    Mean End Distance: 258.03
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
    Mean Start Distance: 809.49
    Mean End Distance: 558.21

Ground Truth Coverage:
  Advance: Measured=8 | Proxy=2 | Missing=0 | Completed=10 | Proxy Mean ΔDistance=-130.49
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 349.81 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 349.81
  Mean Duration: 1.92 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 13 | Completed: 12 | Interrupted: 1
  Attribution Coverage: 13/13
  Hit Actions: 0 | Miss Actions: 12 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 300.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 287.12 | N=13
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 300.95
  Mean Duration: 2.49 sec | N=12
  Abort Reasons: {'episode_terminal': 1}

========== Policy Evaluation ==========
Proposals: 31
Overrides: 0
Override Rate: 0.00%
Dispatches: 31
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 13
  Advance: 10
  SearchTurnRight: 4
  Attack1: 2
  PatrolStepRight: 1
  EvadeBack: 1

Override Counts:
========================================
備註: 這場超誇張 對柱子attack2了超多下 甚至不是牆角

========== Episode 44 Summary ==========
Actor actor_0 | Policy Step: 33 |  Map: castle | 
Result: Boss Loss | Steps: 44 | Duration: 66.50 sec | 
Selected Return: -6.80 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.80 | 

Actions:
  Advance: 22
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 2
  SearchTurnLeft: 1
  SearchTurnRight: 4
  EvadeBack: 1
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 2
  Attack2: 11
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 25 |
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
  Overall: N=28
    TP=13 | TN=4 | FP=9 | FN=2
    Accuracy=60.71% | Precision=59.09% | Recall=86.67%
    Specificity=30.77% | F1=70.27%
  Movement: N=9
    TP=8 | TN=0 | FP=1 | FN=0
    Accuracy=88.89% | Precision=88.89% | Recall=100.00%
    Specificity=0.00% | F1=94.12%
  Search: N=6
    TP=0 | TN=4 | FP=0 | FN=2
    Accuracy=66.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=13
    TP=5 | TN=0 | FP=8 | FN=0
    Accuracy=38.46% | Precision=38.46% | Recall=100.00%
    Specificity=0.00% | F1=55.56%

Movement:
  Advance:
    Attempts: 22 | Completed: 22 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 4 | Farther: 4 | Unchanged: 0
    Mean ΔDistance: -29.93
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 2 | Completed: 1 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +2.47

Search:
  SearchTurnLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 113.89
    Mean End Distance: 113.89
  SearchTurnRight:
    Attempts: 4 | Completed: 3 | Aborted: 1
    Reacquired: 0 | Failed: 2
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 576.22
    Mean End Distance: 317.59
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 122.10
    Mean End Distance: 268.07

Ground Truth Coverage:
  Advance: Measured=8 | Proxy=13 | Missing=1 | Completed=22 | Proxy Mean ΔDistance=-9.31
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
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
  Attempts: 2 | Completed: 2 | Interrupted: 0
  Attribution Coverage: 2/2
  Hit Actions: 0 | Miss Actions: 2 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 40.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 376.62 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 376.62
  Mean Duration: 1.94 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 11 | Completed: 11 | Interrupted: 0
  Attribution Coverage: 11/11
  Hit Actions: 0 | Miss Actions: 11 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 220.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 297.34 | N=11
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 297.34
  Mean Duration: 2.48 sec | N=11
  Abort Reasons: None

========== Policy Evaluation ==========
Proposals: 44
Overrides: 0
Override Rate: 0.00%
Dispatches: 44
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 22
  Attack2: 11
  SearchTurnRight: 4
  StrafeRight: 2
  Attack1: 2
  PatrolStepRight: 1
  SearchTurnLeft: 1
  EvadeBack: 1

Override Counts:
========================================

========== Episode 45 Summary ==========
Actor actor_0 | Policy Step: 34 |  Map: castle | 
Result: Boss Loss | Steps: 36 | Duration: 77.95 sec | 
Selected Return: -6.33 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -0.73 | 

Actions:
  Advance: 10
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 1
  SearchTurnLeft: 0
  SearchTurnRight: 7
  EvadeBack: 1
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 3
  Attack2: 14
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
  Overall: N=31
    TP=19 | TN=6 | FP=5 | FN=1
    Accuracy=80.65% | Precision=79.17% | Recall=95.00%
    Specificity=54.55% | F1=86.36%
  Movement: N=7
    TP=6 | TN=0 | FP=1 | FN=0
    Accuracy=85.71% | Precision=85.71% | Recall=100.00%
    Specificity=0.00% | F1=92.31%
  Search: N=7
    TP=0 | TN=6 | FP=0 | FN=1
    Accuracy=85.71% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=17
    TP=13 | TN=0 | FP=4 | FN=0
    Accuracy=76.47% | Precision=76.47% | Recall=100.00%
    Specificity=0.00% | F1=86.67%

Movement:
  Advance:
    Attempts: 10 | Completed: 10 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 5 | Unchanged: 0
    Mean ΔDistance: -70.29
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
    Mean ΔDistance: +271.55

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
    Reacquired: 1 | Failed: 5
    Maintained: 1 | Lost: 0
    Reacquire Rate: 16.67%
    Mean Start Distance: 205.49
    Mean End Distance: 136.97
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
  Advance: Measured=6 | Proxy=4 | Missing=0 | Completed=10 | Proxy Mean ΔDistance=+24.58
  SearchTurnRight: Measured=7 | Proxy=0 | Missing=0 | Completed=7 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 293.07 | N=3
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 293.07
  Mean Duration: 1.93 sec | N=3
  Abort Reasons: None
Attack2:
  Attempts: 14 | Completed: 13 | Interrupted: 1
  Attribution Coverage: 14/14
  Hit Actions: 2 | Miss Actions: 11 | Attributed Hit Rate: 15.38%
  Damage Dealt: 40.00 | Damage Taken: 320.00
  Damage per Matched Attempt: 2.86
  Mean Start Distance: 232.22 | N=14
  Mean Hit Start Distance: 170.78
  Mean Miss Start Distance: 237.55
  Mean Duration: 2.49 sec | N=13
  Abort Reasons: {'episode_terminal': 1}

========== Policy Evaluation ==========
Proposals: 36
Overrides: 0
Override Rate: 0.00%
Dispatches: 36
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 14
  Advance: 10
  SearchTurnRight: 7
  Attack1: 3
  StrafeRight: 1
  EvadeBack: 1

Override Counts:
========================================

========== Episode 46 Summary ==========
Actor actor_0 | Policy Step: 35 |  Map: castle | 
Result: Boss Loss | Steps: 27 | Duration: 57.69 sec | 
Selected Return: -6.37 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.57 | 

Actions:
  Advance: 7
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 2
  SearchTurnLeft: 0
  SearchTurnRight: 8
  EvadeBack: 0
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 1
  Attack2: 8
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 17 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 8 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 20.00 | 
    Player -> Boss: 340.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 160.00 | 
  Raw Damage:
    Boss -> Player: 20.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.2000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.8000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=24
    TP=11 | TN=7 | FP=4 | FN=2
    Accuracy=75.00% | Precision=73.33% | Recall=84.62%
    Specificity=63.64% | F1=78.57%
  Movement: N=6
    TP=4 | TN=0 | FP=2 | FN=0
    Accuracy=66.67% | Precision=66.67% | Recall=100.00%
    Specificity=0.00% | F1=80.00%
  Search: N=9
    TP=0 | TN=7 | FP=0 | FN=2
    Accuracy=77.78% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=9
    TP=7 | TN=0 | FP=2 | FN=0
    Accuracy=77.78% | Precision=77.78% | Recall=100.00%
    Specificity=0.00% | F1=87.50%

Movement:
  Advance:
    Attempts: 7 | Completed: 7 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 4 | Unchanged: 0
    Mean ΔDistance: -65.94
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 2 | Completed: 0 | Aborted: 2
    Abort Reasons: notseeplayer_rejected=2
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
    Attempts: 8 | Completed: 8 | Aborted: 0
    Reacquired: 2 | Failed: 4
    Maintained: 2 | Lost: 0
    Reacquire Rate: 33.33%
    Mean Start Distance: 214.90
    Mean End Distance: 128.95
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 167.20
    Mean End Distance: 235.28

Ground Truth Coverage:
  Advance: Measured=6 | Proxy=0 | Missing=1 | Completed=7 | Proxy Mean ΔDistance=+0.00
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=8 | Proxy=0 | Missing=0 | Completed=8 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 146.75 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 146.75
  Mean Duration: 1.95 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 8 | Completed: 8 | Interrupted: 0
  Attribution Coverage: 8/8
  Hit Actions: 1 | Miss Actions: 7 | Attributed Hit Rate: 12.50%
  Damage Dealt: 20.00 | Damage Taken: 140.00
  Damage per Matched Attempt: 2.50
  Mean Start Distance: 225.97 | N=8
  Mean Hit Start Distance: 82.01
  Mean Miss Start Distance: 246.53
  Mean Duration: 2.48 sec | N=8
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
  SearchTurnRight: 8
  Attack2: 8
  Advance: 7
  StrafeRight: 2
  PatrolStepRight: 1
  Attack1: 1

Override Counts:
========================================