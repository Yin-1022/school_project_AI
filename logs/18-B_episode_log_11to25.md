========== Episode 11 Summary ==========
Actor actor_0 | Policy Step: 10 |  Map: castle | 
Result: Boss Loss | Steps: 31 | Duration: 91.76 sec | 
Selected Return: -6.21 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -0.61 | 

Actions:
  Advance: 11
  Hold: 0
  StrafeLeft: 5
  StrafeRight: 3
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 3
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 1
  Attack2: 5
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 20 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 22 |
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
  Overall: N=18
    TP=10 | TN=2 | FP=5 | FN=1
    Accuracy=66.67% | Precision=66.67% | Recall=90.91%
    Specificity=28.57% | F1=76.92%
  Movement: N=9
    TP=8 | TN=0 | FP=1 | FN=0
    Accuracy=88.89% | Precision=88.89% | Recall=100.00%
    Specificity=0.00% | F1=94.12%
  Search: N=3
    TP=0 | TN=2 | FP=0 | FN=1
    Accuracy=66.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=6
    TP=2 | TN=0 | FP=4 | FN=0
    Accuracy=33.33% | Precision=33.33% | Recall=100.00%
    Specificity=0.00% | F1=50.00%

Movement:
  Advance:
    Attempts: 11 | Completed: 11 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: -4.88
  StrafeLeft:
    Attempts: 5 | Completed: 4 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 1 | Farther: 2 | Unchanged: 1
    Mean ΔDistance: -25.15
  StrafeRight:
    Attempts: 3 | Completed: 1 | Aborted: 2
    Abort Reasons: notseeplayer_rejected=2
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +558.92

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
    Reacquired: 0 | Failed: 2
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 267.76
    Mean End Distance: 189.65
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
    Mean Start Distance: 1044.43
    Mean End Distance: 749.38

Ground Truth Coverage:
  Advance: Measured=4 | Proxy=5 | Missing=2 | Completed=11 | Proxy Mean ΔDistance=+82.06
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00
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
  Damage Dealt: 0.00 | Damage Taken: 80.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 141.15 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 141.15
  Mean Duration: 1.92 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 5 | Completed: 4 | Interrupted: 1
  Attribution Coverage: 5/5
  Hit Actions: 1 | Miss Actions: 3 | Attributed Hit Rate: 25.00%
  Damage Dealt: 40.00 | Damage Taken: 120.00
  Damage per Matched Attempt: 8.00
  Mean Start Distance: 202.18 | N=5
  Mean Hit Start Distance: 179.78
  Mean Miss Start Distance: 220.35
  Mean Duration: 2.49 sec | N=4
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
  Advance: 11
  Attack2: 5
  StrafeLeft: 5
  StrafeRight: 3
  EvadeBack: 3
  SearchTurnRight: 2
  PatrolStepRight: 1
  Attack1: 1

Override Counts:
========================================

========== Episode 12 Summary ==========
Actor actor_0 | Policy Step: 11 |  Map: castle | 
Result: Boss Loss | Steps: 25 | Duration: 90.67 sec | 
Selected Return: -6.35 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.55 | 

Actions:
  Advance: 3
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 6
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 3
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 3
  Attack2: 8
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
  Overall: N=21
    TP=16 | TN=1 | FP=3 | FN=1
    Accuracy=80.95% | Precision=84.21% | Recall=94.12%
    Specificity=25.00% | F1=88.89%
  Movement: N=8
    TP=8 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=2
    TP=0 | TN=1 | FP=0 | FN=1
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=11
    TP=8 | TN=0 | FP=3 | FN=0
    Accuracy=72.73% | Precision=72.73% | Recall=100.00%
    Specificity=0.00% | F1=84.21%

Movement:
  Advance:
    Attempts: 3 | Completed: 3 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +10.20
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 6 | Completed: 6 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: +98.36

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
    Mean Start Distance: 69.74
    Mean End Distance: 371.47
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
    Mean Start Distance: 1002.03
    Mean End Distance: 718.18

Ground Truth Coverage:
  Advance: Measured=2 | Proxy=1 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=-140.41
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=6 | Proxy=0 | Missing=0 | Completed=6 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 238.44 | N=3
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 238.44
  Mean Duration: 1.91 sec | N=3
  Abort Reasons: None
Attack2:
  Attempts: 8 | Completed: 8 | Interrupted: 0
  Attribution Coverage: 8/8
  Hit Actions: 1 | Miss Actions: 7 | Attributed Hit Rate: 12.50%
  Damage Dealt: 20.00 | Damage Taken: 220.00
  Damage per Matched Attempt: 2.50
  Mean Start Distance: 178.07 | N=8
  Mean Hit Start Distance: 142.06
  Mean Miss Start Distance: 183.22
  Mean Duration: 2.48 sec | N=8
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
  Attack2: 8
  StrafeRight: 6
  EvadeBack: 3
  Advance: 3
  Attack1: 3
  PatrolStepRight: 1
  SearchTurnRight: 1

Override Counts:
========================================

========== Episode 13 Summary ==========
Actor actor_0 | Policy Step: 11 |  Map: castle | 
Result: Boss Loss | Steps: 23 | Duration: 91.05 sec | 
Selected Return: -6.40 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.60 | 

Actions:
  Advance: 2
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 5
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 2
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 5
  Attack2: 7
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
    TP=19 | TN=1 | FP=0 | FN=1
    Accuracy=95.24% | Precision=100.00% | Recall=95.00%
    Specificity=100.00% | F1=97.44%
  Movement: N=7
    TP=7 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=2
    TP=0 | TN=1 | FP=0 | FN=1
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=12
    TP=12 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%

Movement:
  Advance:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +58.84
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
    Closer: 2 | Farther: 2 | Unchanged: 1
    Mean ΔDistance: -32.94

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
    Mean Start Distance: 592.75
    Mean End Distance: 256.64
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
  Advance: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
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
  Damage Dealt: 0.00 | Damage Taken: 20.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 227.99 | N=5
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 227.99
  Mean Duration: 1.92 sec | N=5
  Abort Reasons: None
Attack2:
  Attempts: 7 | Completed: 7 | Interrupted: 0
  Attribution Coverage: 7/7
  Hit Actions: 1 | Miss Actions: 6 | Attributed Hit Rate: 14.29%
  Damage Dealt: 20.00 | Damage Taken: 260.00
  Damage per Matched Attempt: 2.86
  Mean Start Distance: 184.08 | N=7
  Mean Hit Start Distance: 78.13
  Mean Miss Start Distance: 201.74
  Mean Duration: 2.49 sec | N=7
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 23
Overrides: 0
Override Rate: 0.00%
Dispatches: 23
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 7
  StrafeRight: 5
  Attack1: 5
  SearchTurnRight: 2
  EvadeBack: 2
  Advance: 2

Override Counts:
========================================

========== Episode 14 Summary ==========
Actor actor_0 | Policy Step: 12 |  Map: castle | 
Result: Boss Loss | Steps: 18 | Duration: 58.24 sec | 
Selected Return: -5.89 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -0.29 | 

Actions:
  Advance: 5
  Hold: 0
  StrafeLeft: 2
  StrafeRight: 2
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 3
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 1
  Attack2: 4
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 19 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 3 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 22 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 40.00 | 
    Player -> Boss: 400.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 100.00 | 
  Raw Damage:
    Boss -> Player: 40.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.4000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.6000 | 
========== Ground Truth Audit ==========
Perception:
  Overall: N=13
    TP=11 | TN=0 | FP=1 | FN=1
    Accuracy=84.62% | Precision=91.67% | Recall=91.67%
    Specificity=0.00% | F1=91.67%
  Movement: N=7
    TP=7 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=1
    TP=0 | TN=0 | FP=0 | FN=1
    Accuracy=0.00% | Precision=N/A | Recall=0.00%
    Specificity=N/A | F1=0.00%
  Attack: N=5
    TP=4 | TN=0 | FP=1 | FN=0
    Accuracy=80.00% | Precision=80.00% | Recall=100.00%
    Specificity=0.00% | F1=88.89%

Movement:
  Advance:
    Attempts: 5 | Completed: 4 | Aborted: 1
    Abort Reasons: episode_terminal=1
    Failure Signals: None
    Closer: 1 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: -25.37
  StrafeLeft:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: -22.11
  StrafeRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +9.94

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
    Mean Start Distance: 844.36
    Mean End Distance: 263.44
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
  Advance: Measured=3 | Proxy=1 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=-179.45
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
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
  Mean Start Distance: 235.00 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 235.00
  Mean Duration: 1.92 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 4 | Completed: 4 | Interrupted: 0
  Attribution Coverage: 4/4
  Hit Actions: 2 | Miss Actions: 2 | Attributed Hit Rate: 50.00%
  Damage Dealt: 40.00 | Damage Taken: 160.00
  Damage per Matched Attempt: 10.00
  Mean Start Distance: 213.26 | N=4
  Mean Hit Start Distance: 162.48
  Mean Miss Start Distance: 264.04
  Mean Duration: 2.48 sec | N=4
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 18
Overrides: 0
Override Rate: 0.00%
Dispatches: 18
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 5
  Attack2: 4
  EvadeBack: 3
  StrafeLeft: 2
  StrafeRight: 2
  SearchTurnRight: 1
  Attack1: 1

Override Counts:
========================================

========== Episode 15 Summary ==========
Actor actor_0 | Policy Step: 12 |  Map: castle | 
Result: Boss Loss | Steps: 21 | Duration: 48.33 sec | 
Selected Return: -6.00 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -0.40 | 

Actions:
  Advance: 5
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 2
  SearchTurnLeft: 4
  SearchTurnRight: 1
  EvadeBack: 2
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 2
  Attack2: 4
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 22 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 24 |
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
  Overall: N=15
    TP=9 | TN=3 | FP=1 | FN=2
    Accuracy=80.00% | Precision=90.00% | Recall=81.82%
    Specificity=75.00% | F1=85.71%
  Movement: N=4
    TP=4 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=5
    TP=0 | TN=3 | FP=0 | FN=2
    Accuracy=60.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=6
    TP=5 | TN=0 | FP=1 | FN=0
    Accuracy=83.33% | Precision=83.33% | Recall=100.00%
    Specificity=0.00% | F1=90.91%

Movement:
  Advance:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +31.98
  StrafeLeft:
    Attempts: 1 | Completed: 0 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: -59.19

Search:
  SearchTurnLeft:
    Attempts: 4 | Completed: 4 | Aborted: 0
    Reacquired: 0 | Failed: 3
    Maintained: 0 | Lost: 1
    Reacquire Rate: 0.00%
    Mean Start Distance: 162.18
    Mean End Distance: 140.94
  SearchTurnRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 706.98
    Mean End Distance: 118.99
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
  Advance: Measured=2 | Proxy=3 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=-124.56
  SearchTurnLeft: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0
========== Combat Evaluation ==========
Attack1:
  Attempts: 2 | Completed: 1 | Interrupted: 1
  Attribution Coverage: 2/2
  Hit Actions: 0 | Miss Actions: 1 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 40.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 187.98 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 201.54
  Mean Duration: 1.91 sec | N=1
  Abort Reasons: {'episode_terminal': 1}
Attack2:
  Attempts: 4 | Completed: 4 | Interrupted: 0
  Attribution Coverage: 4/4
  Hit Actions: 2 | Miss Actions: 2 | Attributed Hit Rate: 50.00%
  Damage Dealt: 40.00 | Damage Taken: 120.00
  Damage per Matched Attempt: 10.00
  Mean Start Distance: 253.58 | N=4
  Mean Hit Start Distance: 204.13
  Mean Miss Start Distance: 303.03
  Mean Duration: 2.48 sec | N=4
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 21
Overrides: 0
Override Rate: 0.00%
Dispatches: 21
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 5
  Attack2: 4
  SearchTurnLeft: 4
  EvadeBack: 2
  Attack1: 2
  StrafeRight: 2
  SearchTurnRight: 1
  StrafeLeft: 1

Override Counts:
========================================

========== Episode 16 Summary ==========
Actor actor_0 | Policy Step: 13 |  Map: castle | 
Result: Boss Loss | Steps: 31 | Duration: 68.61 sec | 
Selected Return: -6.64 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.64 | 

Actions:
  Advance: 8
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 9
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 2
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 4
  Attack2: 6
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 15 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 6 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 21 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 340.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 160.00 | 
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
    TP=17 | TN=1 | FP=4 | FN=1
    Accuracy=78.26% | Precision=80.95% | Recall=94.44%
    Specificity=20.00% | F1=87.18%
  Movement: N=11
    TP=10 | TN=0 | FP=1 | FN=0
    Accuracy=90.91% | Precision=90.91% | Recall=100.00%
    Specificity=0.00% | F1=95.24%
  Search: N=2
    TP=0 | TN=1 | FP=0 | FN=1
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=10
    TP=7 | TN=0 | FP=3 | FN=0
    Accuracy=70.00% | Precision=70.00% | Recall=100.00%
    Specificity=0.00% | F1=82.35%

Movement:
  Advance:
    Attempts: 8 | Completed: 8 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +115.82
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 9 | Completed: 8 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 7 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +73.00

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
    Mean Start Distance: 724.42
    Mean End Distance: 718.10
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
  Advance: Measured=3 | Proxy=4 | Missing=1 | Completed=8 | Proxy Mean ΔDistance=-121.39
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=8 | Proxy=0 | Missing=0 | Completed=8 | Proxy Mean ΔDistance=+0.00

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
  Damage Dealt: 0.00 | Damage Taken: 60.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 153.55 | N=4
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 141.10
  Mean Duration: 1.94 sec | N=3
  Abort Reasons: {'episode_terminal': 1}
Attack2:
  Attempts: 6 | Completed: 6 | Interrupted: 0
  Attribution Coverage: 6/6
  Hit Actions: 0 | Miss Actions: 6 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 200.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 297.56 | N=6
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 297.56
  Mean Duration: 2.49 sec | N=6
  Abort Reasons: None

========== Policy Evaluation ==========
Proposals: 31
Overrides: 0
Override Rate: 0.00%
Dispatches: 31
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  StrafeRight: 9
  Advance: 8
  Attack2: 6
  Attack1: 4
  SearchTurnRight: 2
  EvadeBack: 2

Override Counts:
========================================

========== Episode 17 Summary ==========
Actor actor_0 | Policy Step: 14 |  Map: castle | 
Result: Boss Loss | Steps: 27 | Duration: 54.86 sec | 
Selected Return: -6.41 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.61 | 

Actions:
  Advance: 7
  Hold: 0
  StrafeLeft: 3
  StrafeRight: 4
  SearchTurnLeft: 2
  SearchTurnRight: 0
  EvadeBack: 3
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 2
  Attack2: 5
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 19 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 5 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 24 |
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
  Overall: N=17
    TP=12 | TN=2 | FP=2 | FN=1
    Accuracy=82.35% | Precision=85.71% | Recall=92.31%
    Specificity=50.00% | F1=88.89%
  Movement: N=7
    TP=7 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=3
    TP=0 | TN=2 | FP=0 | FN=1
    Accuracy=66.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=7
    TP=5 | TN=0 | FP=2 | FN=0
    Accuracy=71.43% | Precision=71.43% | Recall=100.00%
    Specificity=0.00% | F1=83.33%

Movement:
  Advance:
    Attempts: 7 | Completed: 7 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -13.31
  StrafeLeft:
    Attempts: 3 | Completed: 1 | Aborted: 2
    Abort Reasons: notseeplayer_rejected=2
    Failure Signals: None
    Closer: 0 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -434.65
  StrafeRight:
    Attempts: 4 | Completed: 4 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +286.30

Search:
  SearchTurnLeft:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 2
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 170.74
    Mean End Distance: 165.61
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
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 1339.86
    Mean End Distance: 996.35

Ground Truth Coverage:
  Advance: Measured=2 | Proxy=4 | Missing=1 | Completed=7 | Proxy Mean ΔDistance=-4.72
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 153.76 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 153.76
  Mean Duration: 1.92 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 5 | Completed: 5 | Interrupted: 0
  Attribution Coverage: 5/5
  Hit Actions: 1 | Miss Actions: 4 | Attributed Hit Rate: 20.00%
  Damage Dealt: 20.00 | Damage Taken: 140.00
  Damage per Matched Attempt: 4.00
  Mean Start Distance: 282.30 | N=5
  Mean Hit Start Distance: 220.86
  Mean Miss Start Distance: 297.67
  Mean Duration: 2.50 sec | N=5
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
  Advance: 7
  Attack2: 5
  StrafeRight: 4
  StrafeLeft: 3
  EvadeBack: 3
  SearchTurnLeft: 2
  Attack1: 2
  PatrolStepRight: 1

Override Counts:
========================================

========== Episode 18 Summary ==========
Actor actor_0 | Policy Step: 15 |  Map: castle | 
Result: Boss Loss | Steps: 27 | Duration: 55.69 sec | 
Selected Return: -6.00 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -0.40 | 

Actions:
  Advance: 8
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 5
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 3
  PatrolRight: 2
  PatrolLeft: 1
  Attack1: 2
  Attack2: 4
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 0 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 23 |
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
=====================================
========== Ground Truth Audit ==========
Perception:
  Overall: N=18
    TP=11 | TN=4 | FP=2 | FN=1
    Accuracy=83.33% | Precision=84.62% | Recall=91.67%
    Specificity=66.67% | F1=88.00%
  Movement: N=7
    TP=6 | TN=0 | FP=1 | FN=0
    Accuracy=85.71% | Precision=85.71% | Recall=100.00%
    Specificity=0.00% | F1=92.31%
  Search: N=5
    TP=0 | TN=4 | FP=0 | FN=1
    Accuracy=80.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=6
    TP=5 | TN=0 | FP=1 | FN=0
    Accuracy=83.33% | Precision=83.33% | Recall=100.00%
    Specificity=0.00% | F1=90.91%

Movement:
  Advance:
    Attempts: 8 | Completed: 8 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +62.77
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
    Closer: 3 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -33.32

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
    Mean Start Distance: 788.53
    Mean End Distance: 788.34
  PatrolStepLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 1 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 100.00%
    Mean Start Distance: 1173.31
    Mean End Distance: 473.03
  PatrolStepRight:
    Attempts: 2 | Completed: 1 | Aborted: 1
    Reacquired: 0 | Failed: 1
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 461.66
    Mean End Distance: 292.62

Ground Truth Coverage:
  Advance: Measured=3 | Proxy=5 | Missing=0 | Completed=8 | Proxy Mean ΔDistance=+18.01
  PatrolStepLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00

Diagnostics:
  Unmatched Status: 0
  Unmatched Distance: 0
  Unmatched Failure Signal: 0
  Action Mismatch: 0
========================================
========== Combat Evaluation ==========
Attack1:
  Attempts: 2 | Completed: 2 | Interrupted: 0
  Attribution Coverage: 2/2
  Hit Actions: 1 | Miss Actions: 1 | Attributed Hit Rate: 50.00%
  Damage Dealt: 20.00 | Damage Taken: 20.00
  Damage per Matched Attempt: 10.00
  Mean Start Distance: 262.53 | N=2
  Mean Hit Start Distance: 415.82
  Mean Miss Start Distance: 109.24
  Mean Duration: 1.91 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 4 | Completed: 4 | Interrupted: 0
  Attribution Coverage: 4/4
  Hit Actions: 1 | Miss Actions: 3 | Attributed Hit Rate: 25.00%
  Damage Dealt: 20.00 | Damage Taken: 80.00
  Damage per Matched Attempt: 5.00
  Mean Start Distance: 405.47 | N=4
  Mean Hit Start Distance: 139.75
  Mean Miss Start Distance: 494.04
  Mean Duration: 2.48 sec | N=4
  Abort Reasons: None
========================================
========== Policy Evaluation ==========
Proposals: 27
Overrides: 0
Override Rate: 0.00%
Dispatches: 27
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 8
  StrafeRight: 5
  Attack2: 4
  EvadeBack: 3
  SearchTurnRight: 2
  Attack1: 2
  PatrolStepRight: 2
  PatrolStepLeft: 1

Override Counts:
========================================

========== Episode 19 Summary ==========
Actor actor_0 | Policy Step: 15 |  Map: castle | 
Result: Boss Loss | Steps: 18 | Duration: 52.61 sec | 
Selected Return: -5.90 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -0.30 | 

Actions:
  Advance: 4
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 2
  SearchTurnLeft: 0
  SearchTurnRight: 4
  EvadeBack: 2
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 1
  Attack2: 4
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 20 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 22 |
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
  Overall: N=12
    TP=7 | TN=3 | FP=1 | FN=1
    Accuracy=83.33% | Precision=87.50% | Recall=87.50%
    Specificity=75.00% | F1=87.50%
  Movement: N=3
    TP=3 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=4
    TP=0 | TN=3 | FP=0 | FN=1
    Accuracy=75.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=5
    TP=4 | TN=0 | FP=1 | FN=0
    Accuracy=80.00% | Precision=80.00% | Recall=100.00%
    Specificity=0.00% | F1=88.89%

Movement:
  Advance:
    Attempts: 4 | Completed: 4 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +6.57
  StrafeLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -139.42
  StrafeRight:
    Attempts: 2 | Completed: 1 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 1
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
    Reacquired: 1 | Failed: 2
    Maintained: 1 | Lost: 0
    Reacquire Rate: 33.33%
    Mean Start Distance: 428.29
    Mean End Distance: 206.31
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
  Advance: Measured=1 | Proxy=2 | Missing=1 | Completed=4 | Proxy Mean ΔDistance=-43.43
  SearchTurnRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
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
  Mean Start Distance: 100.17 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 100.17
  Mean Duration: 1.88 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 4 | Completed: 4 | Interrupted: 0
  Attribution Coverage: 4/4
  Hit Actions: 2 | Miss Actions: 2 | Attributed Hit Rate: 50.00%
  Damage Dealt: 40.00 | Damage Taken: 120.00
  Damage per Matched Attempt: 10.00
  Mean Start Distance: 156.25 | N=4
  Mean Hit Start Distance: 159.01
  Mean Miss Start Distance: 153.49
  Mean Duration: 2.50 sec | N=4
  Abort Reasons: None

========== Policy Evaluation ==========
Proposals: 18
Overrides: 0
Override Rate: 0.00%
Dispatches: 18
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  SearchTurnRight: 4
  Attack2: 4
  Advance: 4
  EvadeBack: 2
  StrafeRight: 2
  StrafeLeft: 1
  Attack1: 1

Override Counts:
========================================

========== Episode 20 Summary ==========
Actor actor_0 | Policy Step: 16 |  Map: castle | 
Result: Boss Loss | Steps: 28 | Duration: 59.16 sec | 
Selected Return: -6.67 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.67 | 

Actions:
  Advance: 6
  Hold: 0
  StrafeLeft: 4
  StrafeRight: 4
  SearchTurnLeft: 0
  SearchTurnRight: 3
  EvadeBack: 3
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 1
  Attack2: 7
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
  Overall: N=19
    TP=16 | TN=2 | FP=0 | FN=1
    Accuracy=94.74% | Precision=100.00% | Recall=94.12%
    Specificity=100.00% | F1=96.97%
  Movement: N=8
    TP=8 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=3
    TP=0 | TN=2 | FP=0 | FN=1
    Accuracy=66.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=8
    TP=8 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%

Movement:
  Advance:
    Attempts: 6 | Completed: 6 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +53.25
  StrafeLeft:
    Attempts: 4 | Completed: 3 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 2 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -51.10
  StrafeRight:
    Attempts: 4 | Completed: 3 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 1 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: -60.37

Search:
  SearchTurnLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  SearchTurnRight:
    Attempts: 3 | Completed: 2 | Aborted: 1
    Reacquired: 0 | Failed: 1
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 456.97
    Mean End Distance: 168.53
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
  Advance: Measured=2 | Proxy=3 | Missing=1 | Completed=6 | Proxy Mean ΔDistance=+150.88
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 69.12 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 69.12
  Mean Duration: 1.91 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 7 | Completed: 7 | Interrupted: 0
  Attribution Coverage: 7/7
  Hit Actions: 0 | Miss Actions: 7 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 140.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 225.45 | N=7
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 225.45
  Mean Duration: 2.49 sec | N=7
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
  Attack2: 7
  Advance: 6
  StrafeLeft: 4
  StrafeRight: 4
  SearchTurnRight: 3
  EvadeBack: 3
  Attack1: 1

Override Counts:
========================================

========== Episode 21 Summary ==========
Actor actor_0 | Policy Step: 16 |  Map: castle | 
Result: Boss Loss | Steps: 33 | Duration: 55.89 sec | 
Selected Return: -6.66 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.66 | 

Actions:
  Advance: 13
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 5
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 2
  PatrolRight: 0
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
  Overall: N=22
    TP=15 | TN=1 | FP=5 | FN=1
    Accuracy=72.73% | Precision=75.00% | Recall=93.75%
    Specificity=16.67% | F1=83.33%
  Movement: N=10
    TP=9 | TN=0 | FP=1 | FN=0
    Accuracy=90.00% | Precision=90.00% | Recall=100.00%
    Specificity=0.00% | F1=94.74%
  Search: N=2
    TP=0 | TN=1 | FP=0 | FN=1
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=10
    TP=6 | TN=0 | FP=4 | FN=0
    Accuracy=60.00% | Precision=60.00% | Recall=100.00%
    Specificity=0.00% | F1=75.00%

Movement:
  Advance:
    Attempts: 13 | Completed: 13 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: +6.19
  StrafeLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +62.22
  StrafeRight:
    Attempts: 5 | Completed: 3 | Aborted: 2
    Abort Reasons: notseeplayer_rejected=1, episode_terminal=1
    Failure Signals: None
    Closer: 3 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +28.38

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
    Mean Start Distance: 671.91
    Mean End Distance: 367.60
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
  Advance: Measured=5 | Proxy=7 | Missing=1 | Completed=13 | Proxy Mean ΔDistance=-66.70
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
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
  Mean Start Distance: 396.18 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 396.18
  Mean Duration: 1.93 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 8 | Completed: 8 | Interrupted: 0
  Attribution Coverage: 8/8
  Hit Actions: 0 | Miss Actions: 8 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 260.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 222.55 | N=8
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 222.55
  Mean Duration: 2.48 sec | N=8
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
  Advance: 13
  Attack2: 8
  StrafeRight: 5
  SearchTurnRight: 2
  EvadeBack: 2
  Attack1: 2
  StrafeLeft: 1

Override Counts:
========================================

========== Episode 22 Summary ==========
Actor actor_0 | Policy Step: 17 |  Map: castle | 
Result: Boss Loss | Steps: 25 | Duration: 65.38 sec | 
Selected Return: -6.32 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.52 | 

Actions:
  Advance: 8
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 1
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 3
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 3
  Attack2: 8
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 25 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 0 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 20.00 | 
    Player -> Boss: 500.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 0.00 | 
  Raw Damage:
    Boss -> Player: 20.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.2000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.8000 | 
=====================================
========== Ground Truth Audit ==========
Perception:
  Overall: N=19
    TP=16 | TN=0 | FP=2 | FN=1
    Accuracy=84.21% | Precision=88.89% | Recall=94.12%
    Specificity=0.00% | F1=91.43%
  Movement: N=7
    TP=6 | TN=0 | FP=1 | FN=0
    Accuracy=85.71% | Precision=85.71% | Recall=100.00%
    Specificity=0.00% | F1=92.31%
  Search: N=1
    TP=0 | TN=0 | FP=0 | FN=1
    Accuracy=0.00% | Precision=N/A | Recall=0.00%
    Specificity=N/A | F1=0.00%
  Attack: N=11
    TP=10 | TN=0 | FP=1 | FN=0
    Accuracy=90.91% | Precision=90.91% | Recall=100.00%
    Specificity=0.00% | F1=95.24%

Movement:
  Advance:
    Attempts: 8 | Completed: 8 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +16.03
  StrafeLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +225.37
  StrafeRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -163.25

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
    Mean Start Distance: 788.96
    Mean End Distance: 197.14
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
  Advance: Measured=5 | Proxy=3 | Missing=0 | Completed=8 | Proxy Mean ΔDistance=+47.45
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
  Damage Dealt: 0.00 | Damage Taken: 20.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 141.31 | N=3
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 141.31
  Mean Duration: 1.92 sec | N=3
  Abort Reasons: None
Attack2:
  Attempts: 8 | Completed: 7 | Interrupted: 1
  Attribution Coverage: 8/8
  Hit Actions: 1 | Miss Actions: 6 | Attributed Hit Rate: 14.29%
  Damage Dealt: 20.00 | Damage Taken: 280.00
  Damage per Matched Attempt: 2.50
  Mean Start Distance: 176.02 | N=8
  Mean Hit Start Distance: 270.34
  Mean Miss Start Distance: 139.41
  Mean Duration: 2.49 sec | N=7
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
  Advance: 8
  Attack2: 8
  EvadeBack: 3
  Attack1: 3
  SearchTurnRight: 1
  StrafeRight: 1
  StrafeLeft: 1

Override Counts:
========================================

========== Episode 23 Summary ==========
Actor actor_0 | Policy Step: 18 |  Map: castle | 
Result: Boss Loss | Steps: 32 | Duration: 63.72 sec | 
Selected Return: -6.59 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.79 | 

Actions:
  Advance: 8
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 5
  SearchTurnLeft: 0
  SearchTurnRight: 0
  EvadeBack: 3
  PatrolRight: 5
  PatrolLeft: 0
  Attack1: 2
  Attack2: 8
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 19 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 6 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 20.00 | 
    Player -> Boss: 380.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 120.00 | 
  Raw Damage:
    Boss -> Player: 20.00/ 100.00 | 
    Player -> Boss: 500.00/ 500.00 | 
  Normalized Damage:
    Damage Dealt (Boss -> Player): 0.2000 | 
    Damage Taken (Player -> Boss): 1.0000 | 
    Net Damage (Dealt - Taken): -0.8000 | 
========== Ground Truth Audit ==========
Perception:
  Overall: N=22
    TP=16 | TN=2 | FP=2 | FN=2
    Accuracy=81.82% | Precision=88.89% | Recall=88.89%
    Specificity=50.00% | F1=88.89%
  Movement: N=8
    TP=7 | TN=0 | FP=1 | FN=0
    Accuracy=87.50% | Precision=87.50% | Recall=100.00%
    Specificity=0.00% | F1=93.33%
  Search: N=4
    TP=0 | TN=2 | FP=0 | FN=2
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=10
    TP=9 | TN=0 | FP=1 | FN=0
    Accuracy=90.00% | Precision=90.00% | Recall=100.00%
    Specificity=0.00% | F1=94.74%

Movement:
  Advance:
    Attempts: 8 | Completed: 8 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +17.72
  StrafeLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +191.15
  StrafeRight:
    Attempts: 5 | Completed: 2 | Aborted: 3
    Abort Reasons: notseeplayer_rejected=3
    Failure Signals: None
    Closer: 1 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +25.58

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
    Attempts: 5 | Completed: 5 | Aborted: 0
    Reacquired: 0 | Failed: 2
    Maintained: 2 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 509.19
    Mean End Distance: 438.23

Ground Truth Coverage:
  Advance: Measured=5 | Proxy=3 | Missing=0 | Completed=8 | Proxy Mean ΔDistance=-24.72
  PatrolStepRight: Measured=4 | Proxy=1 | Missing=0 | Completed=5 | Proxy Mean ΔDistance=+151.84
  StrafeLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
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
  Hit Actions: 0 | Miss Actions: 2 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 0.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 120.99 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 120.99
  Mean Duration: 1.91 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 8 | Completed: 8 | Interrupted: 0
  Attribution Coverage: 8/8
  Hit Actions: 1 | Miss Actions: 7 | Attributed Hit Rate: 12.50%
  Damage Dealt: 20.00 | Damage Taken: 300.00
  Damage per Matched Attempt: 2.50
  Mean Start Distance: 216.41 | N=8
  Mean Hit Start Distance: 172.27
  Mean Miss Start Distance: 222.71
  Mean Duration: 2.48 sec | N=8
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
  Advance: 8
  Attack2: 8
  PatrolStepRight: 5
  StrafeRight: 5
  EvadeBack: 3
  Attack1: 2
  StrafeLeft: 1

Override Counts:
========================================
筆記: 這場開局終於不是直接searchTurn而是先strafe+advance了
===

========== Episode 24 Summary ==========
Actor actor_0 | Policy Step: 19 |  Map: castle | 
Result: Boss Loss | Steps: 20 | Duration: 49.39 sec | 
Selected Return: -6.18 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.38 | 

Actions:
  Advance: 1
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 4
  SearchTurnLeft: 1
  SearchTurnRight: 1
  EvadeBack: 1
  PatrolRight: 2
  PatrolLeft: 1
  Attack1: 1
  Attack2: 8
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 17 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 4 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 21 |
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
  Overall: N=19
    TP=12 | TN=3 | FP=2 | FN=2
    Accuracy=78.95% | Precision=85.71% | Recall=85.71%
    Specificity=60.00% | F1=85.71%
  Movement: N=5
    TP=5 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=5
    TP=0 | TN=3 | FP=0 | FN=2
    Accuracy=60.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=9
    TP=7 | TN=0 | FP=2 | FN=0
    Accuracy=77.78% | Precision=77.78% | Recall=100.00%
    Specificity=0.00% | F1=87.50%

Movement:
  Advance:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: -68.43
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 4 | Completed: 4 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +184.55

Search:
  SearchTurnLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 134.97
    Mean End Distance: 113.78
  SearchTurnRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 1 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 100.00%
    Mean Start Distance: 173.87
    Mean End Distance: 118.12
  PatrolStepLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 70.80
    Mean End Distance: 161.71
  PatrolStepRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 1
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 564.60
    Mean End Distance: 486.12

Ground Truth Coverage:
  Advance: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  PatrolStepLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  PatrolStepRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 253.90 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 253.90
  Mean Duration: 1.92 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 8 | Completed: 7 | Interrupted: 1
  Attribution Coverage: 8/8
  Hit Actions: 1 | Miss Actions: 6 | Attributed Hit Rate: 14.29%
  Damage Dealt: 20.00 | Damage Taken: 160.00
  Damage per Matched Attempt: 2.50
  Mean Start Distance: 204.30 | N=8
  Mean Hit Start Distance: 95.74
  Mean Miss Start Distance: 189.19
  Mean Duration: 2.48 sec | N=7
  Abort Reasons: {'episode_terminal': 1}
========== Policy Evaluation ==========
Proposals: 20
Overrides: 0
Override Rate: 0.00%
Dispatches: 20
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 8
  StrafeRight: 4
  PatrolStepRight: 2
  SearchTurnRight: 1
  Advance: 1
  Attack1: 1
  PatrolStepLeft: 1
  SearchTurnLeft: 1
  EvadeBack: 1

Override Counts:
========================================
筆記: 這場開局: patrol + strafe
===

========== Episode 25 Summary ==========
Actor actor_0 | Policy Step: 19 |  Map: castle | 
Result: Boss Loss | Steps: 24 | Duration: 46.42 sec | 
Selected Return: -6.27 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.47 | 

Actions:
  Advance: 8
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 4
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 2
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 1
  Attack2: 8
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 21 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 23 |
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
  Overall: N=18
    TP=15 | TN=0 | FP=2 | FN=1
    Accuracy=83.33% | Precision=88.24% | Recall=93.75%
    Specificity=0.00% | F1=90.91%
  Movement: N=8
    TP=8 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=1
    TP=0 | TN=0 | FP=0 | FN=1
    Accuracy=0.00% | Precision=N/A | Recall=0.00%
    Specificity=N/A | F1=0.00%
  Attack: N=9
    TP=7 | TN=0 | FP=2 | FN=0
    Accuracy=77.78% | Precision=77.78% | Recall=100.00%
    Specificity=0.00% | F1=87.50%

Movement:
  Advance:
    Attempts: 8 | Completed: 8 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: -18.76
  StrafeLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 4 | Completed: 4 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 4 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +56.07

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
    Mean Start Distance: 1162.44
    Mean End Distance: 545.38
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
  Advance: Measured=4 | Proxy=4 | Missing=0 | Completed=8 | Proxy Mean ΔDistance=+14.77
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 415.28 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 415.28
  Mean Duration: 1.91 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 8 | Completed: 7 | Interrupted: 1
  Attribution Coverage: 8/8
  Hit Actions: 0 | Miss Actions: 7 | Attributed Hit Rate: 0.00%
  Damage Dealt: 20.00 | Damage Taken: 260.00
  Damage per Matched Attempt: 2.50
  Mean Start Distance: 226.05 | N=8
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 248.34
  Mean Duration: 2.49 sec | N=7
  Abort Reasons: {'episode_terminal': 1}
========== Policy Evaluation ==========
Proposals: 24
Overrides: 0
Override Rate: 0.00%
Dispatches: 24
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 8
  Advance: 8
  StrafeRight: 4
  EvadeBack: 2
  SearchTurnRight: 1
  Attack1: 1

Override Counts:
========================================
筆記: 這場開局回到老樣子 searchTurn + evadeBack
===

========== Episode 26 Summary ==========
Actor actor_0 | Policy Step: 20 |  Map: castle | 
Result: Boss Loss | Steps: 30 | Duration: 107.31 sec | 
Selected Return: -6.19 | 

Reward Channels:
  High: -5.00 |   Medium: -0.60 |   Low: -0.59 | 

Actions:
  Advance: 8
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 5
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 2
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 2
  Attack2: 10
=====================================
Attributed Hits:
  Boss -> Player: 2 |   Player -> Boss: 21 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 2 |   Player -> Boss: 23 |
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
  Overall: N=26
    TP=22 | TN=2 | FP=1 | FN=1
    Accuracy=92.31% | Precision=95.65% | Recall=95.65%
    Specificity=66.67% | F1=95.65%
  Movement: N=11
    TP=11 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=3
    TP=0 | TN=2 | FP=0 | FN=1
    Accuracy=66.67% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=12
    TP=11 | TN=0 | FP=1 | FN=0
    Accuracy=91.67% | Precision=91.67% | Recall=100.00%
    Specificity=0.00% | F1=95.65%

Movement:
  Advance:
    Attempts: 8 | Completed: 8 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 4 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +72.73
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
    Closer: 0 | Farther: 5 | Unchanged: 0
    Mean ΔDistance: -71.15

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
    Mean Start Distance: 723.33
    Mean End Distance: 584.80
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
    Mean Start Distance: 121.34
    Mean End Distance: 156.96

Ground Truth Coverage:
  Advance: Measured=6 | Proxy=2 | Missing=0 | Completed=8 | Proxy Mean ΔDistance=-37.29
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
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
  Hit Actions: 1 | Miss Actions: 1 | Attributed Hit Rate: 50.00%
  Damage Dealt: 20.00 | Damage Taken: 40.00
  Damage per Matched Attempt: 10.00
  Mean Start Distance: 408.09 | N=2
  Mean Hit Start Distance: 746.96
  Mean Miss Start Distance: 69.21
  Mean Duration: 1.91 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 10 | Completed: 10 | Interrupted: 0
  Attribution Coverage: 10/10
  Hit Actions: 1 | Miss Actions: 9 | Attributed Hit Rate: 10.00%
  Damage Dealt: 20.00 | Damage Taken: 280.00
  Damage per Matched Attempt: 2.00
  Mean Start Distance: 276.32 | N=10
  Mean Hit Start Distance: 75.30
  Mean Miss Start Distance: 298.66
  Mean Duration: 2.49 sec | N=10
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
  Attack2: 10
  Advance: 8
  StrafeRight: 5
  SearchTurnRight: 2
  Attack1: 2
  EvadeBack: 2
  PatrolStepRight: 1

Override Counts:
========================================

========== Episode 27 Summary ==========
Actor actor_0 | Policy Step: 21 |  Map: castle | 
Result: Boss Loss | Steps: 29 | Duration: 85.05 sec | 
Selected Return: -6.68 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.88 | 

Actions:
  Advance: 5
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 4
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 2
  PatrolRight: 4
  PatrolLeft: 0
  Attack1: 4
  Attack2: 8
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 19 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 6 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 25 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 20.00 | 
    Player -> Boss: 380.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 120.00 | 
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
    TP=10 | TN=3 | FP=6 | FN=2
    Accuracy=61.90% | Precision=62.50% | Recall=83.33%
    Specificity=33.33% | F1=71.43%
  Movement: N=4
    TP=3 | TN=0 | FP=1 | FN=0
    Accuracy=75.00% | Precision=75.00% | Recall=100.00%
    Specificity=0.00% | F1=85.71%
  Search: N=5
    TP=0 | TN=3 | FP=0 | FN=2
    Accuracy=60.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=12
    TP=7 | TN=0 | FP=5 | FN=0
    Accuracy=58.33% | Precision=58.33% | Recall=100.00%
    Specificity=0.00% | F1=73.68%

Movement:
  Advance:
    Attempts: 5 | Completed: 5 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 0 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: -78.57
  StrafeLeft:
    Attempts: 1 | Completed: 0 | Aborted: 1
    Abort Reasons: notseeplayer_rejected=1
    Failure Signals: None
    Closer: 0 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +0.00
  StrafeRight:
    Attempts: 4 | Completed: 2 | Aborted: 2
    Abort Reasons: notseeplayer_rejected=2
    Failure Signals: None
    Closer: 2 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +57.29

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
    Mean Start Distance: 700.57
    Mean End Distance: 143.34
  PatrolStepLeft:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00
  PatrolStepRight:
    Attempts: 4 | Completed: 4 | Aborted: 0
    Reacquired: 0 | Failed: 3
    Maintained: 0 | Lost: 1
    Reacquire Rate: 0.00%
    Mean Start Distance: 169.10
    Mean End Distance: 231.37

Ground Truth Coverage:
  Advance: Measured=2 | Proxy=2 | Missing=1 | Completed=5 | Proxy Mean ΔDistance=+136.54
  PatrolStepRight: Measured=4 | Proxy=0 | Missing=0 | Completed=4 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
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
  Mean Start Distance: 157.40 | N=4
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 157.40
  Mean Duration: 1.93 sec | N=4
  Abort Reasons: None
Attack2:
  Attempts: 8 | Completed: 8 | Interrupted: 0
  Attribution Coverage: 8/8
  Hit Actions: 1 | Miss Actions: 7 | Attributed Hit Rate: 12.50%
  Damage Dealt: 20.00 | Damage Taken: 220.00
  Damage per Matched Attempt: 2.50
  Mean Start Distance: 257.80 | N=8
  Mean Hit Start Distance: 127.68
  Mean Miss Start Distance: 276.39
  Mean Duration: 2.50 sec | N=8
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 29
Overrides: 0
Override Rate: 0.00%
Dispatches: 29
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 8
  Advance: 5
  Attack1: 4
  StrafeRight: 4
  PatrolStepRight: 4
  EvadeBack: 2
  SearchTurnRight: 1
  StrafeLeft: 1

Override Counts:
========================================

========== Episode 28 Summary ==========
Actor actor_0 | Policy Step: 21 |  Map: castle | 
Result: Boss Loss | Steps: 31 | Duration: 64.50 sec | 
Selected Return: -6.61 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.61 | 

Actions:
  Advance: 9
  Hold: 0
  StrafeLeft: 1
  StrafeRight: 2
  SearchTurnLeft: 1
  SearchTurnRight: 2
  EvadeBack: 4
  PatrolRight: 0
  PatrolLeft: 1
  Attack1: 3
  Attack2: 8
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 1 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 24 |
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
  Overall: N=23
    TP=17 | TN=1 | FP=2 | FN=3
    Accuracy=78.26% | Precision=89.47% | Recall=85.00%
    Specificity=33.33% | F1=87.18%
  Movement: N=8
    TP=8 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=4
    TP=0 | TN=1 | FP=0 | FN=3
    Accuracy=25.00% | Precision=N/A | Recall=0.00%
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
    Closer: 3 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +29.71
  StrafeLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +212.84
  StrafeRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 1 | Farther: 1 | Unchanged: 0
    Mean ΔDistance: +243.47

Search:
  SearchTurnLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 1 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 253.21
    Mean End Distance: 393.66
  SearchTurnRight:
    Attempts: 2 | Completed: 2 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 2 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 785.34
    Mean End Distance: 258.21
  PatrolStepLeft:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 1 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 100.00%
    Mean Start Distance: 110.63
    Mean End Distance: 97.76
  PatrolStepRight:
    Attempts: 0 | Completed: 0 | Aborted: 0
    Reacquired: 0 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 0.00
    Mean End Distance: 0.00

Ground Truth Coverage:
  Advance: Measured=5 | Proxy=4 | Missing=0 | Completed=9 | Proxy Mean ΔDistance=-20.01
  PatrolStepLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeLeft: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 406.48 | N=3
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 406.48
  Mean Duration: 1.94 sec | N=3
  Abort Reasons: None
Attack2:
  Attempts: 8 | Completed: 8 | Interrupted: 0
  Attribution Coverage: 8/8
  Hit Actions: 0 | Miss Actions: 8 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 280.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 222.66 | N=8
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 222.66
  Mean Duration: 2.49 sec | N=8
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 31
Overrides: 0
Override Rate: 0.00%
Dispatches: 31
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 9
  Attack2: 8
  EvadeBack: 4
  Attack1: 3
  SearchTurnRight: 2
  StrafeRight: 2
  PatrolStepLeft: 1
  SearchTurnLeft: 1
  StrafeLeft: 1

Override Counts:
========================================

========== Episode 29 Summary ==========
Actor actor_0 | Policy Step: 22 |  Map: castle | 
Result: Boss Loss | Steps: 33 | Duration: 128.89 sec | 
Selected Return: -6.64 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.65 | 

Actions:
  Advance: 10
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 1
  SearchTurnLeft: 4
  SearchTurnRight: 1
  EvadeBack: 2
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 2
  Attack2: 12
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 23 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 0 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 23 |
=====================================
Damage Audit:
  Attributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 500.00 | 
  Unattributed Damage:
    Boss -> Player: 0.00 | 
    Player -> Boss: 0.00 | 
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
    TP=17 | TN=5 | FP=3 | FN=1
    Accuracy=84.62% | Precision=85.00% | Recall=94.44%
    Specificity=62.50% | F1=89.47%
  Movement: N=6
    TP=6 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=6
    TP=0 | TN=5 | FP=0 | FN=1
    Accuracy=83.33% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=14
    TP=11 | TN=0 | FP=3 | FN=0
    Accuracy=78.57% | Precision=78.57% | Recall=100.00%
    Specificity=0.00% | F1=88.00%

Movement:
  Advance:
    Attempts: 10 | Completed: 10 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 3 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: +87.10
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
    Mean ΔDistance: +369.30

Search:
  SearchTurnLeft:
    Attempts: 4 | Completed: 3 | Aborted: 1
    Reacquired: 1 | Failed: 2
    Maintained: 0 | Lost: 0
    Reacquire Rate: 33.33%
    Mean Start Distance: 167.28
    Mean End Distance: 185.70
  SearchTurnRight:
    Attempts: 1 | Completed: 1 | Aborted: 0
    Reacquired: 1 | Failed: 0
    Maintained: 0 | Lost: 0
    Reacquire Rate: 100.00%
    Mean Start Distance: 480.13
    Mean End Distance: 143.96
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
    Mean Start Distance: 1356.97
    Mean End Distance: 1267.91

Ground Truth Coverage:
  Advance: Measured=5 | Proxy=5 | Missing=0 | Completed=10 | Proxy Mean ΔDistance=+24.56
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnLeft: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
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
  Damage Dealt: 0.00 | Damage Taken: 20.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 380.41 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 380.41
  Mean Duration: 1.94 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 12 | Completed: 12 | Interrupted: 0
  Attribution Coverage: 12/12
  Hit Actions: 0 | Miss Actions: 12 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 220.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 382.56 | N=12
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 382.56
  Mean Duration: 2.49 sec | N=12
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
  Attack2: 12
  Advance: 10
  SearchTurnLeft: 4
  EvadeBack: 2
  Attack1: 2
  PatrolStepRight: 1
  SearchTurnRight: 1
  StrafeRight: 1

Override Counts:
========================================

========== Episode 30 Summary ==========
Actor actor_0 | Policy Step: 23 |  Map: castle | 
Result: Boss Loss | Steps: 23 | Duration: 41.94 sec | 
Selected Return: -6.40 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.60 | 

Actions:
  Advance: 10
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 4
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 0
  PatrolRight: 1
  PatrolLeft: 0
  Attack1: 1
  Attack2: 6
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 18 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 4 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 22 |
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
  Overall: N=12
    TP=8 | TN=1 | FP=2 | FN=1
    Accuracy=75.00% | Precision=80.00% | Recall=88.89%
    Specificity=33.33% | F1=84.21%
  Movement: N=3
    TP=3 | TN=0 | FP=0 | FN=0
    Accuracy=100.00% | Precision=100.00% | Recall=100.00%
    Specificity=N/A | F1=100.00%
  Search: N=2
    TP=0 | TN=1 | FP=0 | FN=1
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=7
    TP=5 | TN=0 | FP=2 | FN=0
    Accuracy=71.43% | Precision=71.43% | Recall=100.00%
    Specificity=0.00% | F1=83.33%

Movement:
  Advance:
    Attempts: 10 | Completed: 10 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +55.07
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
    Closer: 1 | Farther: 0 | Unchanged: 0
    Mean ΔDistance: +146.58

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
    Reacquired: 0 | Failed: 1
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 194.29
    Mean End Distance: 194.29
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
    Mean Start Distance: 393.09
    Mean End Distance: 92.00

Ground Truth Coverage:
  Advance: Measured=2 | Proxy=6 | Missing=2 | Completed=10 | Proxy Mean ΔDistance=-26.01
  PatrolStepRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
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
  Mean Start Distance: 455.08 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 455.08
  Mean Duration: 1.91 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 6 | Completed: 6 | Interrupted: 0
  Attribution Coverage: 6/6
  Hit Actions: 1 | Miss Actions: 5 | Attributed Hit Rate: 16.67%
  Damage Dealt: 20.00 | Damage Taken: 200.00
  Damage per Matched Attempt: 3.33
  Mean Start Distance: 166.47 | N=6
  Mean Hit Start Distance: 69.59
  Mean Miss Start Distance: 185.85
  Mean Duration: 2.48 sec | N=6
  Abort Reasons: None

========== Policy Evaluation ==========
Proposals: 23
Overrides: 0
Override Rate: 0.00%
Dispatches: 23
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 10
  Attack2: 6
  StrafeRight: 4
  PatrolStepRight: 1
  Attack1: 1
  SearchTurnRight: 1

Override Counts:
========================================
筆記: 這場前半段有卡牆限象，後來有解掉 (一連串對牆advance+attack，後有searchTurn)，但花太多時間所以吃到太多傷害

========== Episode 31 Summary ==========
Actor actor_0 | Policy Step: 23 |  Map: castle | 
Result: Boss Loss | Steps: 23 | Duration: 51.53 sec | 
Selected Return: -6.30 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.50 | 

Actions:
  Advance: 7
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 1
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 3
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 2
  Attack2: 8
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 22 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 24 |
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
  Overall: N=18
    TP=12 | TN=1 | FP=4 | FN=1
    Accuracy=72.22% | Precision=75.00% | Recall=92.31%
    Specificity=20.00% | F1=82.76%
  Movement: N=6
    TP=5 | TN=0 | FP=1 | FN=0
    Accuracy=83.33% | Precision=83.33% | Recall=100.00%
    Specificity=0.00% | F1=90.91%
  Search: N=2
    TP=0 | TN=1 | FP=0 | FN=1
    Accuracy=50.00% | Precision=N/A | Recall=0.00%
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
    Closer: 2 | Farther: 3 | Unchanged: 0
    Mean ΔDistance: -28.75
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
    Mean ΔDistance: +140.83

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
    Mean Start Distance: 701.38
    Mean End Distance: 291.37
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
  Advance: Measured=5 | Proxy=2 | Missing=0 | Completed=7 | Proxy Mean ΔDistance=-255.58
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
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
  Mean Start Distance: 225.02 | N=2
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 225.02
  Mean Duration: 1.95 sec | N=2
  Abort Reasons: None
Attack2:
  Attempts: 8 | Completed: 7 | Interrupted: 1
  Attribution Coverage: 8/8
  Hit Actions: 1 | Miss Actions: 6 | Attributed Hit Rate: 14.29%
  Damage Dealt: 20.00 | Damage Taken: 240.00
  Damage per Matched Attempt: 2.50
  Mean Start Distance: 252.24 | N=8
  Mean Hit Start Distance: 178.84
  Mean Miss Start Distance: 284.58
  Mean Duration: 2.52 sec | N=7
  Abort Reasons: {'episode_terminal': 1}
========== Policy Evaluation ==========
Proposals: 23
Overrides: 0
Override Rate: 0.00%
Dispatches: 23
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Attack2: 8
  Advance: 7
  EvadeBack: 3
  SearchTurnRight: 2
  Attack1: 2
  StrafeRight: 1

Override Counts:
========================================

========== Episode 32 Summary ==========
Actor actor_0 | Policy Step: 24 |  Map: castle | 
Result: Boss Loss | Steps: 31 | Duration: 101.22 sec | 
Selected Return: -6.59 | 

Reward Channels:
  High: -5.00 |   Medium: -1.00 |   Low: -0.59 | 

Actions:
  Advance: 12
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 3
  SearchTurnLeft: 0
  SearchTurnRight: 2
  EvadeBack: 1
  PatrolRight: 2
  PatrolLeft: 0
  Attack1: 1
  Attack2: 10
=====================================
Attributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 19 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 4 | 

Raw UE Hit Events:
  Boss -> Player: 0 |   Player -> Boss: 23 |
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
  Overall: N=24
    TP=7 | TN=3 | FP=13 | FN=1
    Accuracy=41.67% | Precision=35.00% | Recall=87.50%
    Specificity=18.75% | F1=50.00%
  Movement: N=9
    TP=5 | TN=0 | FP=4 | FN=0
    Accuracy=55.56% | Precision=55.56% | Recall=100.00%
    Specificity=0.00% | F1=71.43%
  Search: N=4
    TP=0 | TN=3 | FP=0 | FN=1
    Accuracy=75.00% | Precision=N/A | Recall=0.00%
    Specificity=100.00% | F1=0.00%
  Attack: N=11
    TP=2 | TN=0 | FP=9 | FN=0
    Accuracy=18.18% | Precision=18.18% | Recall=100.00%
    Specificity=0.00% | F1=30.77%

Movement:
  Advance:
    Attempts: 12 | Completed: 12 | Aborted: 0
    Abort Reasons: None
    Failure Signals: None
    Closer: 2 | Farther: 4 | Unchanged: 0
    Mean ΔDistance: +5.84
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
    Closer: 1 | Farther: 2 | Unchanged: 0
    Mean ΔDistance: -124.85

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
    Reacquired: 0 | Failed: 2
    Maintained: 0 | Lost: 0
    Reacquire Rate: 0.00%
    Mean Start Distance: 119.63
    Mean End Distance: 86.51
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
    Mean Start Distance: 387.81
    Mean End Distance: 417.77

Ground Truth Coverage:
  Advance: Measured=6 | Proxy=6 | Missing=0 | Completed=12 | Proxy Mean ΔDistance=-212.04
  PatrolStepRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  SearchTurnRight: Measured=2 | Proxy=0 | Missing=0 | Completed=2 | Proxy Mean ΔDistance=+0.00
  StrafeRight: Measured=3 | Proxy=0 | Missing=0 | Completed=3 | Proxy Mean ΔDistance=+0.00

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
  Mean Start Distance: 349.06 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 349.06
  Mean Duration: 2.05 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 10 | Completed: 10 | Interrupted: 0
  Attribution Coverage: 10/10
  Hit Actions: 0 | Miss Actions: 10 | Attributed Hit Rate: 0.00%
  Damage Dealt: 0.00 | Damage Taken: 260.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 330.99 | N=10
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 330.99
  Mean Duration: 2.47 sec | N=10
  Abort Reasons: None
========== Policy Evaluation ==========
Proposals: 31
Overrides: 0
Override Rate: 0.00%
Dispatches: 31
No Dispatch: 0
Dispatched Overrides: 0
Dispatch Override Rate: 0.00%

Proposal Counts:
  Advance: 12
  Attack2: 10
  StrafeRight: 3
  PatrolStepRight: 2
  SearchTurnRight: 2
  Attack1: 1
  EvadeBack: 1

Override Counts:
========================================

========== Episode 33 Summary ==========
Actor actor_0 | Policy Step: 25 |  Map: castle | 
Result: Boss Loss | Steps: 24 | Duration: 89.94 sec | 
Selected Return: -6.19 | 

Reward Channels:
  High: -5.00 |   Medium: -0.80 |   Low: -0.39 | 

Actions:
  Advance: 13
  Hold: 0
  StrafeLeft: 0
  StrafeRight: 1
  SearchTurnLeft: 0
  SearchTurnRight: 1
  EvadeBack: 1
  PatrolRight: 0
  PatrolLeft: 0
  Attack1: 1
  Attack2: 7
=====================================
Attributed Hits:
  Boss -> Player: 1 |   Player -> Boss: 21 | 

Unattributed Hits:
  Boss -> Player: 0 |   Player -> Boss: 2 | 

Raw UE Hit Events:
  Boss -> Player: 1 |   Player -> Boss: 23 |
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
  Overall: N=16
    TP=9 | TN=0 | FP=6 | FN=1
    Accuracy=56.25% | Precision=60.00% | Recall=90.00%
    Specificity=0.00% | F1=72.00%
  Movement: N=7
    TP=5 | TN=0 | FP=2 | FN=0
    Accuracy=71.43% | Precision=71.43% | Recall=100.00%
    Specificity=0.00% | F1=83.33%
  Search: N=1
    TP=0 | TN=0 | FP=0 | FN=1
    Accuracy=0.00% | Precision=N/A | Recall=0.00%
    Specificity=N/A | F1=0.00%
  Attack: N=8
    TP=4 | TN=0 | FP=4 | FN=0
    Accuracy=50.00% | Precision=50.00% | Recall=100.00%
    Specificity=0.00% | F1=66.67%

Movement:
  Advance:
    Attempts: 13 | Completed: 12 | Aborted: 1
    Abort Reasons: episode_terminal=1
    Failure Signals: None
    Closer: 0 | Farther: 6 | Unchanged: 0
    Mean ΔDistance: -40.16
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
    Mean ΔDistance: -16.55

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
    Mean Start Distance: 627.06
    Mean End Distance: 317.57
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
  Advance: Measured=6 | Proxy=6 | Missing=0 | Completed=12 | Proxy Mean ΔDistance=+55.74
  SearchTurnRight: Measured=1 | Proxy=0 | Missing=0 | Completed=1 | Proxy Mean ΔDistance=+0.00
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
  Damage Dealt: 0.00 | Damage Taken: 40.00
  Damage per Matched Attempt: 0.00
  Mean Start Distance: 300.66 | N=1
  Mean Hit Start Distance: N/A
  Mean Miss Start Distance: 300.66
  Mean Duration: 1.92 sec | N=1
  Abort Reasons: None
Attack2:
  Attempts: 7 | Completed: 7 | Interrupted: 0
  Attribution Coverage: 7/7
  Hit Actions: 1 | Miss Actions: 6 | Attributed Hit Rate: 14.29%
  Damage Dealt: 20.00 | Damage Taken: 300.00
  Damage per Matched Attempt: 2.86
  Mean Start Distance: 184.35 | N=7
  Mean Hit Start Distance: 75.90
  Mean Miss Start Distance: 202.42
  Mean Duration: 2.48 sec | N=7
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
  Advance: 13
  Attack2: 7
  SearchTurnRight: 1
  EvadeBack: 1
  StrafeRight: 1
  Attack1: 1

Override Counts:
========================================