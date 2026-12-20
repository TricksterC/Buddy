# Problems an AMR must solve

| # | Question | Name | Depends on |
|---|---|---|---|
| 0 | What can I measure? | Sensing | nothing |
| 1 | Where am I? | Localization | 0, 2 |
| 2 | What does the world look like? | Mapping | 0, 1 |
| 3 | Where should I go? | Labeled goals | 1, 2 |
| 4 | How do I get there? | Path planning | 1, 2, 3 |
| 5a | Is something in the way? | Obstacle detection | 0, 1 |
| 5b | What do I do about it? | Replanning | 4, 5a |
| 6a | Is each wheel at the speed I asked for? | Wheel speed control | 0 (encoders) |
| 6b | Am I following the path? | Path following | 1, 4 |
| 7 | How do the parts talk? | Communication | all |
| 8 | What am I doing, and is it working? | State and monitoring | all |

Build order: 0 and 6a, then 1 and 2, then 3 and 4, then 5 and 6b. Row 7 sits under everything; row 8 watches everything.

## Notes

**0. Sensing**
- Lidar: the shape of the world around the robot. Weak spot: it needs something to see.
- IMU: turn rate and acceleration. Good for rotation; bad for distance, which drifts within seconds.
- Wheel encoders: wheel turns, which give distance. Weak spot: they can't tell when a wheel slips.
- No GPS, since the robot is indoors.

**1 + 2. SLAM**
- Counting wheel turns (dead reckoning) drifts. Correct it by matching what the sensors see against a map.
- Localization and mapping each need the other, so neither is ever 100% certain.
- Scan matching: overlapping scans line up to show how far the robot really moved.
- Loop closure: recognising a place you have been before. Open question: what does that do to accumulated drift?

**3. Goals.** A map is only geometry. A human labels places on it ("kitchen", "dock").

**4. Planning.** Open question: what makes a route likely to succeed?

**5. Obstacles.** Two layers: a permanent saved map (walls) and a live layer of whatever the sensors see now. Only the permanent map is saved.

**6a. Wheel speed loop**
- Compare the target speed with the speed the encoders measure, adjust the motor power (PWM) with a PID, and repeat many times a second.
- If power is maxed and the wheel is still too slow for long enough, raise a fault (stuck wheel) and ask for help (row 8).
- Open question: how to detect a slipping wheel, when the encoders look fine but the robot isn't moving.

**6b. Path following.** Closed loop: keep comparing the position with the path and re-command several times a second.

**7. Communication.** Many small programs, not one big one.
- Advantage: one crashing doesn't kill everything.
- Risk: integration gets messy without clear interfaces.

**8. State and monitoring.** The robot always knows its state (idle, navigating, waiting, stuck, fault) and gets health checks from every row. A dashboard shows this to the user.
