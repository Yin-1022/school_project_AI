========== Episode 1 Summary ==========
Actor actor_0 | Policy Step: 1 |  Map: castle | 
Result: Boss Loss | Steps: 45 | Duration: 142.25 sec | 
Selected Return: -6.08 | 

Reward Channels:
  High: -5.00 |   Medium: -0.40 |   Low: -0.68 | 

Actions:
  Advance: 10
  Hold: 0
  StrafeLeft: 3
  StrafeRight: 4
  SearchTurnLeft: 6
  SearchTurnRight: 5
  EvadeBack: 2
  PatrolRight: 0
  PatrolLeft: 1
  Attack1: 7
  Attack2: 7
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
  Overall: N=39
    TP=24 | TN=8 | FP=3 | FN=4
    Accuracy=82.05% | Precision=88.89% | Recall=85.71%
    Specificity=72.73% | F1=87.27%
  Movement: N=13
    TP=13 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=12
    TP=0 | TN=8 | FP=0 | FN=4
    Accuracy=66.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=14
    TP=11 | TN=0 | FP=3 | FN=0
    Accuracy=78.57% | Precision=78.57% | Recall=100.00%
    Specificity=0.00% | F1=88.00%

Movement:
  Advance:
    Attempts: 10 | Completed: 9 | Aborted: 1
    Abort Reasons: episode_terminal=1
    Failure Signals: None
    Closer: 5 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +77.60
  StrafeLeft:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +60.00
  StrafeRight:
    Attempts: 4 | Completed: 4 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +43.81

Search:
  SearchTurnLeft:
    Attempts: 6 | Completed: 6 | Aborted: 0
    Reacquired: 1 | Failed: 3
    Maintained: 1 | Lost: 1
    Reacquire Rate: 25.00%
    Mean Start Distance: 478.55
    Mean End Distance: 312.70
  SearchTurnRight:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Reacquired: 1 | Failed: 3
    Maintained: 1 | Lost: 0
    Reacquire Rate: 25.00%
    Mean Start Distance: 314.57
    Mean End Distance: 324.82
  PatrolStepLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 1
    Reacquire Rate: 0.00%
    Mean Start Distance: 666.93
    Mean End Distance: 452.23
  PatrolStepRight:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00

Ground Truth Coverage:
  Advance: Measured=6 | Proxy=3 | Missing=0 | Completed=9 | Proxy Mean ΔDistance=-75.34
  PatrolStepLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=6 | Proxy=0 | Missing=0 | Completed=6 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 7 | Completed: 7 | Interrupted: 0
  Attribution Coverage: 7/7
  Hit Actions: 0 | Miss Actions: 7 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 60.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 182.80 | N=7
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 182.80
  Mean Duration: 1.92 sec | N=7
  Abort Reasons: None
Attack2:
  Attempts: 7 | Completed: 7 | Interrupted: 0
  Attribution Coverage: 7/7
  Hit Actions: 3 | Miss Actions: 4 | Attributed Hit Rate: 42.86%
  Damage Dealt: 60.00 | Damage Taken: 140.00
  Damage per Matched Attempt: 8.57
  Mean Start Distance: 344.36 | N=7
  Mean Hit Start Distance: 148.31
  Mean Miss Start Distance: 491.40
  Mean Duration: 2.49 sec | N=7
  Abort Reasons: None

========== Policy Evaluation ==========
Proposals: 45
Overrides: 0
Override Rate: 0.00%
Dispatches: 45
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 10
  Attack1: 7
  Attack2: 7
  SearchTurnLeft: 6
  SearchTurnRight: 5
  StrafeRight: 4
  StrafeLeft: 3
  EvadeBack: 2
  PatrolStepLeft: 1

Override Counts:
========================================

========== Episode 2 Summary ==========
Actor actor_0 | Policy Step: 2 |  Map: castle | 
Result: Boss Loss | Steps: 54 | Duration: 65.76 sec | 
Selected Return: -7.06 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -1.06 | 

Actions:
  Advance: 25
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 12
  SearchTurnLeft: 0
  SearchTurnRight: 0
  EvadeBack: 1
  PatrolRight: 3
  PatrolLeft: 0
  Attack1: 6
  Attack2: 6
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
  Overall: N=26
    TP=14 | TN=2 | FP=9 | FN=1
    Accuracy=61.54% | Precision=60.87% | Recall=93.33%
    Specificity=18.18% | F1=73.68%
  Movement: N=11
    TP=10 | TN=0 | FP=1 | FN=0
    Accuracy=90.91% | Precision=90.91% | Recall=100.00%
    Specificity=0.00% | F1=95.24%
  Search: N=3
    TP=0 | TN=2 | FP=0 | FN=1
    Accuracy=66.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=12
    TP=4 | TN=0 | FP=8 | FN=0
    Accuracy=33.33% | Precision=33.33% | Recall=100.00%
    Specificity=0.00% | F1=50.00%

Movement:
  Advance:
    Attempts: 25 | Completed: 25 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +61.45
  StrafeLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -80.27
  StrafeRight:
    Attempts: 12 | Completed: 7 | Aborted: 5
    Abort Reasons: notseeplayer_rejected=5
    Failure Signals: None
    Closer: 5 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +174.89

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
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 0 | Failed: 2
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 585.69
    Mean End Distance: 446.35

Ground Truth Coverage:
  Advance: Measured=3 | Proxy=17 | Missing=5 | Completed=25 | Proxy Mean ΔDistance=-23.05
  PatrolStepRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=7 | Proxy=0 | Missing=0 | Completed=7 | Proxy Mean ΔDistance=+0.00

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
  Damage Dealt: 0.00 | Damage Taken: 100.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 143.42 | N=6
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 143.32
  Mean Duration: 1.93 sec | N=5
  Abort Reasons: {'episode_terminal': 1}
Attack2:
  Attempts: 6 | Completed: 6 | Interrupted: 0
  Attribution Coverage: 6/6
  Hit Actions: 0 | Miss Actions: 6 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 60.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 235.19 | N=6
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 235.19
  Mean Duration: 2.50 sec | N=6
  Abort Reasons: None

========== Policy Evaluation ==========
Proposals: 54
Overrides: 0
Override Rate: 0.00%
Dispatches: 54
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 25
  StrafeRight: 12
  Attack1: 6
  Attack2: 6
  PatrolStepRight: 3
  EvadeBack: 1
  StrafeLeft: 1

Override Counts:
========================================

========== Episode 3 Summary ==========
Actor actor_0 | Policy Step: 3 |  Map: castle | 
Result: Boss Loss | Steps: 41 | Duration: 154.31 sec | 
Selected Return: -5.86 | 

Reward Channels:
  High: -5.00 |   Medium: -0.20 |   Low: -0.66 | 

Actions:
  Advance: 11
  Hold: 0
  StrafeLeft: 2
  StrafeRight: 7
  SearchTurnLeft: 2
  SearchTurnRight: 5
  EvadeBack: 2
  PatrolRight: 0
  PatrolLeft: 1
  Attack1: 0
  Attack2: 11
=====================================
Attributed Hits:
  Boss -> Player: 4 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 4 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 80.00 | 
    Player -> Boss: 460.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 40.00 | 
  Raw Damage:
    Boss -> Player: 80.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.8000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.2000 | 
========== Ground Truth Audit ==========
Perception:
  Overall: N=31
    TP=17 | TN=4 | FP=6 | FN=4
    Accuracy=67.74% | Precision=73.91% | Recall=80.95%
    Specificity=40.00% | F1=77.27%
  Movement: N=12
    TP=11 | TN=0 | FP=1 | FN=0
    Accuracy=91.67% | Precision=91.67% | Recall=100.00%
    Specificity=0.00% | F1=95.65%
  Search: N=8
    TP=0 | TN=4 | FP=0 | FN=4
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=11
    TP=6 | TN=0 | FP=5 | FN=0
    Accuracy=54.55% | Precision=54.55% | Recall=100.00%
    Specificity=0.00% | F1=70.59%

Movement:
  Advance:
    Attempts: 11 | Completed: 11 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: -42.64
  StrafeLeft:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +32.75
  StrafeRight:
    Attempts: 7 | Completed: 6 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 2 | Farther: 4 | Unchanged: 0
    Mean ΔDistance: +46.95

Search:
  SearchTurnLeft:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 319.06
    Mean End Distance: 159.26
  SearchTurnRight:
    Attempts: 5 | Completed: 4 | Aborted: 1
    Reacquired: 0 | Failed: 2
    Maintained: 2 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 667.34
    Mean End Distance: 499.52
  PatrolStepLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 402.47
    Mean End Distance: 281.06
  PatrolStepRight:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00

Ground Truth Coverage:
  Advance: Measured=4 | Proxy=6 | Missing=1 | Completed=11 | Proxy Mean ΔDistance=-139.08
  PatrolStepLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=6 | Proxy=0 | Missing=0 | Completed=6 | Proxy Mean ΔDistance=+0.00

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
  Hit Actions: 4 | Miss Actions: 7 | Attributed Hit Rate: 36.36%
  Damage Dealt: 80.00 | Damage Taken: 240.00
  Damage per Matched Attempt: 7.27
  Mean Start Distance: 236.25 | N=11
  Mean Hit Start Distance: 137.73
  Mean Miss Start Distance: 292.55
  Mean Duration: 2.49 sec | N=11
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
  Attack2: 11
  Advance: 11
  StrafeRight: 7
  SearchTurnRight: 5
  SearchTurnLeft: 2
  StrafeLeft: 2
  EvadeBack: 2
  PatrolStepLeft: 1

Override Counts:
========================================

========== Episode 4 Summary ==========
Actor actor_0 | Policy Step: 4 |  Map: castle | 
Result: Boss Loss | Steps: 24 | Duration: 247.31 sec | 
Selected Return: -6.55 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.55 | 

Actions:
  Advance: 6
  Hold: 0
  StrafeLeft: 2
  StrafeRight: 0
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 2
  PatrolRight: 0
  PatrolLeft: 2
  Attack1: 5
  Attack2: 6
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
  Overall: N=20
    TP=13 | TN=1 | FP=4 | FN=2
    Accuracy=70.00% | Precision=76.47% | Recall=86.67%
    Specificity=20.00% | F1=81.25%
  Movement: N=6
    TP=5 | TN=0 | FP=1 | FN=0
    Accuracy=83.33% | Precision=83.33% | Recall=100.00%
    Specificity=0.00% | F1=90.91%
  Search: N=3
    TP=0 | TN=1 | FP=0 | FN=2
    Accuracy=33.33% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=11
    TP=8 | TN=0 | FP=3 | FN=0
    Accuracy=72.73% | Precision=72.73% | Recall=100.00%
    Specificity=0.00% | F1=84.21%

Movement:
  Advance:
    Attempts: 6 | Completed: 6 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +8.05
  StrafeLeft:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: -162.26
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
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 1
    Reacquire Rate: 0.00%
    Mean Start Distance: 246.09
    Mean End Distance: 178.26
  PatrolStepLeft:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 1 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 100.00%
    Mean Start Distance: 444.70
    Mean End Distance: 363.34
  PatrolStepRight:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00

Ground Truth Coverage:
  Advance: Measured=4 | Proxy=2 | Missing=0 | Completed=6 | Proxy Mean ΔDistance=-130.64
  PatrolStepLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 241.72 | N=5
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 241.72
  Mean Duration: 1.93 sec | N=5
  Abort Reasons: None
Attack2:
  Attempts: 6 | Completed: 6 | Interrupted: 0
  Attribution Coverage: 6/6
  Hit Actions: 0 | Miss Actions: 6 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 200.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 256.92 | N=6
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 256.92
  Mean Duration: 2.49 sec | N=6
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
  Advance: 6
  Attack2: 6
  Attack1: 5
  PatrolStepLeft: 2
  EvadeBack: 2
  StrafeLeft: 2
  SearchTurnRight: 1

Override Counts:
========================================

========== Episode 5 Summary ==========
Actor actor_0 | Policy Step: 5 |  Map: castle | 
Result: Boss Loss | Steps: 28 | Duration: 45.64 sec | 
Selected Return: -6.54 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.54 | 

Actions:
  Advance: 8
  Hold: 0
  StrafeLeft: 3
  StrafeRight: 7
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 3
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 2
  Attack2: 3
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
  Overall: N=16
    TP=12 | TN=0 | FP=2 | FN=2
    Accuracy=75.00% | Precision=85.71% | Recall=85.71%
    Specificity=0.00% | F1=85.71%
  Movement: N=9
    TP=9 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=2
    TP=0 | TN=0 | FP=0 | FN=2
    Accuracy=0.00% | Precision=N/A | Recall=0.00%
    Specificity=N/A | F1=0.00%
  Attack: N=5
    TP=3 | TN=0 | FP=2 | FN=0
    Accuracy=60.00% | Precision=60.00% | Recall=100.00%
    Specificity=0.00% | F1=75.00%

Movement:
  Advance:
    Attempts: 8 | Completed: 8 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.49
  StrafeLeft:
    Attempts: 3 | Completed: 1 | Aborted: 2
    Abort Reasons: notseeplayer_rejected=1, episode_terminal=1
    Failure Signals: None
    Closer: 0 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -144.39
  StrafeRight:
    Attempts: 7 | Completed: 6 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 1 | Farther: 3 | Unchanged: 2
    Mean ΔDistance: -21.50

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
    Mean Start Distance: 733.45
    Mean End Distance: 678.99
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
  Advance: Measured=1 | Proxy=6 | Missing=1 | Completed=8 | Proxy Mean ΔDistance=-1.42
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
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
  Damage Dealt: 0.00 | Damage Taken: 40.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 147.78 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 147.78
  Mean Duration: 1.91 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 3 | Completed: 3 | Interrupted: 0
  Attribution Coverage: 3/3
  Hit Actions: 0 | Miss Actions: 3 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 120.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 198.57 | N=3
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 198.57
  Mean Duration: 2.49 sec | N=3
  Abort Reasons: None

========== Policy Evaluation ==========
Proposals: 28
Overrides: 0
Override Rate: 0.00%
Dispatches: 28
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 8
  StrafeRight: 7
  EvadeBack: 3
  Attack2: 3
  StrafeLeft: 3
  SearchTurnRight: 2
  Attack1: 2

Override Counts:
========================================

========== Episode 6 Summary ==========
Actor actor_0 | Policy Step: 6 |  Map: castle | 
Result: Boss Loss | Steps: 34 | Duration: 165.39 sec | 
Selected Return: -6.14 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -0.54 | 

Actions:
  Advance: 9
  Hold: 0
  StrafeLeft: 2
  StrafeRight: 5
  SearchTurnLeft: 0
  SearchTurnRight: 3
  EvadeBack: 4
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 4
  Attack2: 7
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
  Overall: N=27
    TP=19 | TN=2 | FP=5 | FN=1
    Accuracy=77.78% | Precision=79.17% | Recall=95.00%
    Specificity=28.57% | F1=86.36%
  Movement: N=13
    TP=12 | TN=0 | FP=1 | FN=0
    Accuracy=92.31% | Precision=92.31% | Recall=100.00%
    Specificity=0.00% | F1=96.00%
  Search: N=3
    TP=0 | TN=2 | FP=0 | FN=1
    Accuracy=66.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=11
    TP=7 | TN=0 | FP=4 | FN=0
    Accuracy=63.64% | Precision=63.64% | Recall=100.00%
    Specificity=0.00% | F1=77.78%

Movement:
  Advance:
    Attempts: 9 | Completed: 9 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: -3.20
  StrafeLeft:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -133.71
  StrafeRight:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 4 | Unchanged: 0
    Mean ΔDistance: -39.43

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
    Mean Start Distance: 484.64
    Mean End Distance: 322.66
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
  Advance: Measured=6 | Proxy=3 | Missing=0 | Completed=9 | Proxy Mean ΔDistance=-157.29
  SearchTurnRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=5 | Proxy=0 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0
========== Combat Evaluation ==========
Attack1:
  Attempts: 4 | Completed: 3 | Interrupted: 1
  Attribution Coverage: 4/4
  Hit Actions: 0 | Miss Actions: 3 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 40.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 251.75 | N=4
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 289.68
  Mean Duration: 1.92 sec | N=3
  Abort Reasons: {'episode_terminal': 1}
Attack2:
  Attempts: 7 | Completed: 7 | Interrupted: 0
  Attribution Coverage: 7/7
  Hit Actions: 2 | Miss Actions: 5 | Attributed Hit Rate: 28.57%
  Damage Dealt: 40.00 | Damage Taken: 160.00
  Damage per Matched Attempt: 5.71
  Mean Start Distance: 153.44 | N=7
  Mean Hit Start Distance: 168.07
  Mean Miss Start Distance: 147.59
  Mean Duration: 2.48 sec | N=7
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
  Advance: 9
  Attack2: 7
  StrafeRight: 5
  EvadeBack: 4
  Attack1: 4
  SearchTurnRight: 3
  StrafeLeft: 2

Override Counts:
========================================

========== Episode 7 Summary ==========
Actor actor_0 | Policy Step: 7 |  Map: castle | 
Result: Boss Loss | Steps: 33 | Duration: 64.86 sec | 
Selected Return: -6.14 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -0.54 | 

Actions:
  Advance: 10
  Hold: 0
  StrafeLeft: 3
  StrafeRight: 1
  SearchTurnLeft: 7
  SearchTurnRight: 2
  EvadeBack: 3
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 3
  Attack2: 4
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
  Overall: N=20
    TP=10 | TN=6 | FP=1 | FN=3
    Accuracy=80.00% | Precision=90.91% | Recall=76.92%
    Specificity=85.71% | F1=83.33%
  Movement: N=4
    TP=4 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=9
    TP=0 | TN=6 | FP=0 | FN=3
    Accuracy=66.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=7
    TP=6 | TN=0 | FP=1 | FN=0
    Accuracy=85.71% | Precision=85.71% | Recall=100.00%
    Specificity=0.00% | F1=92.31%

Movement:
  Advance:
    Attempts: 10 | Completed: 10 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +149.64
  StrafeLeft:
    Attempts: 3 | Completed: 2 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 1 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +9.69
  StrafeRight:
    Attempts: 1 | Completed: 0 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00

Search:
  SearchTurnLeft:
    Attempts: 7 | Completed: 7 | Aborted: 0
    Reacquired: 1 | Failed: 4
    Maintained: 1 | Lost: 1
    Reacquire Rate: 20.00%
    Mean Start Distance: 194.68
    Mean End Distance: 165.65
  SearchTurnRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 577.90
    Mean End Distance: 177.82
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
  Advance: Measured=2 | Proxy=7 | Missing=1 | Completed=10 | Proxy Mean ΔDistance=-118.04
  SearchTurnLeft: Measured=7 | Proxy=0 | Missing=0 | Completed=7 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0

========== Combat Evaluation ==========
Attack1:
  Attempts: 3 | Completed: 3 | Interrupted: 0
  Attribution Coverage: 3/3
  Hit Actions: 1 | Miss Actions: 2 | Attributed Hit Rate: 33.33%
  Damage Dealt: 20.00 | Damage Taken: 40.00
  Damage per Matched Attempt: 6.67
  Mean Start Distance: 292.90 | N=3
  Mean Hit Start Distance: 277.71
  Mean Miss Start Distance: 300.50
  Mean Duration: 1.93 sec | N=3
  Abort Reasons: None
Attack2:
  Attempts: 4 | Completed: 3 | Interrupted: 1
  Attribution Coverage: 4/4
  Hit Actions: 1 | Miss Actions: 2 | Attributed Hit Rate: 33.33%
  Damage Dealt: 20.00 | Damage Taken: 120.00
  Damage per Matched Attempt: 5.00
  Mean Start Distance: 248.00 | N=4
  Mean Hit Start Distance: 115.65
  Mean Miss Start Distance: 343.11
  Mean Duration: 2.48 sec | N=3
  Abort Reasons: {'episode_terminal': 1}

========== Policy Evaluation ==========
Proposals: 33
Overrides: 0
Override Rate: 0.00%
Dispatches: 33
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 10
  SearchTurnLeft: 7
  Attack2: 4
  EvadeBack: 3
  StrafeLeft: 3
  Attack1: 3
  SearchTurnRight: 2
  StrafeRight: 1

Override Counts:
========================================

========== Episode 8 Summary ==========
Actor actor_0 | Policy Step: 8 |  Map: castle | 
Result: Boss Loss | Steps: 21 | Duration: 78.81 sec | 
Selected Return: -5.93 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -0.33 | 

Actions:
  Advance: 2
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 8
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 3
  PatrolRight: 2
  PatrolLeft: 0
  Attack1: 0
  Attack2: 4
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 20 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 4 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 24 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 40.00 | 
    Player -> Boss: 420.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 80.00 | 
  Raw Damage:
    Boss -> Player: 40.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.4000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.6000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=15
    TP=12 | TN=1 | FP=1 | FN=1
    Accuracy=86.67% | Precision=92.31% | Recall=92.31%
    Specificity=50.00% | F1=92.31%
  Movement: N=9
    TP=9 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=2
    TP=0 | TN=1 | FP=0 | FN=1
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=4
    TP=3 | TN=0 | FP=1 | FN=0
    Accuracy=75.00% | Precision=75.00% | Recall=100.00%
    Specificity=0.00% | F1=85.71%

Movement:
  Advance:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +105.30
  StrafeLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -215.71
  StrafeRight:
    Attempts: 8 | Completed: 7 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: cantmove=1
    Closer: 3 | Farther: 3 | Unchanged: 1
    Mean ΔDistance: -8.25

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
    Mean Start Distance: 1310.69
    Mean End Distance: 708.71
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
    Mean Start Distance: 87.80
    Mean End Distance: 339.26

Ground Truth Coverage:
  Advance: Measured=1 | Proxy=1 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+103.00
  PatrolStepRight: Measured=1 | Proxy=1 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+12.10
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=7 | Proxy=0 | Missing=0 | Completed=7 | Proxy Mean ΔDistance=+0.00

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
  Attempts: 4 | Completed: 3 | Interrupted: 1
  Attribution Coverage: 4/4
  Hit Actions: 2 | Miss Actions: 1 | Attributed Hit Rate: 66.67%
  Damage Dealt: 40.00 | Damage Taken: 140.00
  Damage per Matched Attempt: 10.00
  Mean Start Distance: 146.37 | N=4
  Mean Hit Start Distance: 134.82
  Mean Miss Start Distance: 113.43
  Mean Duration: 2.49 sec | N=3
  Abort Reasons: {'episode_terminal': 1}

========== Policy Evaluation ==========
Proposals: 21
Overrides: 0
Override Rate: 0.00%
Dispatches: 21
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  StrafeRight: 8
  Attack2: 4
  EvadeBack: 3
  Advance: 2
  PatrolStepRight: 2
  SearchTurnRight: 1
  StrafeLeft: 1

Override Counts:
========================================

========== Episode 9 Summary ==========
Actor actor_0 | Policy Step: 8 |  Map: castle | 
Result: Boss Loss | Steps: 36 | Duration: 80.95 sec | 
Selected Return: -5.90 | 

Reward Channels:
  High: -5.00 |   Medium: -0.20 |   Low: -0.70 | 

Actions:
  Advance: 8
  Hold: 0
  StrafeLeft: 3
  StrafeRight: 5
  SearchTurnLeft: 3
  SearchTurnRight: 1
  EvadeBack: 1
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 4
  Attack2: 10
=====================================
Attributed Hits:
  Boss -> Player: 4 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 4 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 80.00 | 
    Player -> Boss: 460.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 40.00 | 
  Raw Damage:
    Boss -> Player: 80.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.8000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.2000 | 

========== Ground Truth Audit ==========
Perception:
  Overall: N=30
    TP=23 | TN=3 | FP=2 | FN=2
    Accuracy=86.67% | Precision=92.00% | Recall=92.00%
    Specificity=60.00% | F1=92.00%
  Movement: N=11
    TP=11 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=5
    TP=0 | TN=3 | FP=0 | FN=2
    Accuracy=60.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=14
    TP=12 | TN=0 | FP=2 | FN=0
    Accuracy=85.71% | Precision=85.71% | Recall=100.00%
    Specificity=0.00% | F1=92.31%

Movement:
  Advance:
    Attempts: 8 | Completed: 8 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: -3.85
  StrafeLeft:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +1.42
  StrafeRight:
    Attempts: 5 | Completed: 4 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 2 | Farther: 1 | Unchanged: 1
    Mean ΔDistance: +75.29

Search:
  SearchTurnLeft:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Reacquired: 1 | Failed: 1
    Maintained: 0 | Lost: 1
    Reacquire Rate: 50.00%
    Mean Start Distance: 128.12
    Mean End Distance: 106.55
  SearchTurnRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 1005.73
    Mean End Distance: 401.85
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
    Mean Start Distance: 185.42
    Mean End Distance: 185.07

Ground Truth Coverage:
  Advance: Measured=4 | Proxy=3 | Missing=1 | Completed=8 | Proxy Mean ΔDistance=-93.86
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 292.97 | N=4
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 292.97
  Mean Duration: 1.92 sec | N=4
  Abort Reasons: None
Attack2:
  Attempts: 10 | Completed: 9 | Interrupted: 1
  Attribution Coverage: 10/10
  Hit Actions: 3 | Miss Actions: 6 | Attributed Hit Rate: 33.33%
  Damage Dealt: 80.00 | Damage Taken: 240.00
  Damage per Matched Attempt: 8.00
  Mean Start Distance: 250.50 | N=10
  Mean Hit Start Distance: 140.81
  Mean Miss Start Distance: 335.57
  Mean Duration: 2.48 sec | N=9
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
  Attack2: 10
  Advance: 8
  StrafeRight: 5
  Attack1: 4
  StrafeLeft: 3
  SearchTurnLeft: 3
  SearchTurnRight: 1
  PatrolStepRight: 1
  EvadeBack: 1

Override Counts:
========================================

========== Episode 10 Summary ==========
Actor actor_0 | Policy Step: 9 |  Map: castle | 
Result: Boss Loss | Steps: 27 | Duration: 60.49 sec | 
Selected Return: -6.32 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.52 | 

Actions:
  Advance: 12
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 2
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 4
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 3
  Attack2: 4
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 21 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 4 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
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
  Overall: N=15
    TP=9 | TN=0 | FP=5 | FN=1
    Accuracy=60.00% | Precision=64.29% | Recall=90.00%
    Specificity=0.00% | F1=75.00%
  Movement: N=7
    TP=6 | TN=0 | FP=1 | FN=0
    Accuracy=85.71% | Precision=85.71% | Recall=100.00%
    Specificity=0.00% | F1=92.31%
  Search: N=1
    TP=0 | TN=0 | FP=0 | FN=1
    Accuracy=0.00% | Precision=N/A | Recall=0.00%
    Specificity=N/A | F1=0.00%
  Attack: N=7
    TP=3 | TN=0 | FP=4 | FN=0
    Accuracy=42.86% | Precision=42.86% | Recall=100.00%
    Specificity=0.00% | F1=60.00%

Movement:
  Advance:
    Attempts: 12 | Completed: 11 | Aborted: 1
    Abort Reasons: episode_terminal=1
    Failure Signals: None
    Closer: 3 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +17.47
  StrafeLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -30.51
  StrafeRight:
    Attempts: 2 | Completed: 1 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 0 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -15.35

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
    Mean Start Distance: 666.66
    Mean End Distance: 240.92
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
  Advance: Measured=4 | Proxy=6 | Missing=1 | Completed=11 | Proxy Mean ΔDistance=-29.34
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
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
  Damage Dealt: 0.00 | Damage Taken: 80.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 203.10 | N=3
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 203.10
  Mean Duration: 1.92 sec | N=3
  Abort Reasons: None
Attack2:
  Attempts: 4 | Completed: 4 | Interrupted: 0
  Attribution Coverage: 4/4
  Hit Actions: 1 | Miss Actions: 3 | Attributed Hit Rate: 25.00%
  Damage Dealt: 20.00 | Damage Taken: 100.00
  Damage per Matched Attempt: 5.00
  Mean Start Distance: 271.97 | N=4
  Mean Hit Start Distance: 122.90
  Mean Miss Start Distance: 321.65
  Mean Duration: 2.48 sec | N=4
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
  Advance: 12
  EvadeBack: 4
  Attack2: 4
  Attack1: 3
  StrafeRight: 2
  SearchTurnRight: 1
  StrafeLeft: 1

Override Counts:
========================================