# Decisions

1. **Indoor robot (house, college floor), so no GPS.**
2. **Sensors: 2D lidar, IMU, wheel encoders. No camera for now.** Each covers another's weakness; a camera adds complexity that navigation doesn't need yet.
3. **Build bottom-up, in the order in PROBLEMS.md, starting in simulation.** The simulator provides rows 0 and 6a, so the software can exist before any parts are bought.
4. **Map = permanent saved map + live obstacle layer.** A moved chair shouldn't permanently change the map.
5. **Wheel speed: closed-loop PID on encoder feedback, with stall detection.** Carpet, slopes and battery sag are all corrected without detecting their cause.
6. **Software = many small programs that pass data to each other.** A crash in one doesn't take down all of them. Risk: integration complexity, so each program needs a clear interface.
7. **Every layer that drives motors stops itself on command timeout.** A lost link can't deliver a "stop", so silence must mean stop. First built as the `cmd_vel_watchdog` node (0.5 s); the final layer will be the ESP32 firmware, so it works even if the Pi crashes.
8. **C++ for the robot core, Python for tooling and scripts.** The ros2_control interface and firmware must be C++, and robotics roles expect it; Python keeps test and evaluation tools quick to write.
9. **Command sources publish continuously (≥ 10 Hz), not on change.** Required by decision 7; a one-shot command would be cut off after the timeout.
10. **The repo is the colcon workspace:** packages in `src/`, with `build/`, `install/` and `log/` git-ignored.

## URDF v1

These cover v1 of the URDF model only. The software will have its own versions. Later versions may change them. Weights, friction and tipping are calculated or typical values until they are tested in Gazebo.

### Body and drive

11. **Round body, 360 mm across, 20 mm off the floor.** A circle can spin in place anywhere it fits. Height grew from 70 to 100 mm to make room inside.
12. **Two 80 × 30 mm wheels, 290 mm apart, on a centred axle.** Buddy spins about its own centre, and a 37 mm motor fits inside the body.
13. **Three ball casters: two in front, one at the rear.** One can't balance a centred axle, and a fourth wasn't needed. The pair is in front because braking and bumps throw weight forward.
14. **Casters sit 1 mm above the floor.** This keeps weight on the drive wheels, and rocking under 0.5°.
15. **Flat floors only.** On a ramp or sill the casters can lift the drive wheels: about 4.7 mm on a 5° ramp. The likely fix is sprung wheels, in a later version.
16. **Limits: 0.5 m/s, 0.5 m/s², 0.5 Nm per wheel.** Fully loaded, a flat floor needs about 0.08 Nm per wheel, so there is plenty to spare.

### Deck and lidar

17. **Flat 360 mm plywood deck on four posts, for 1–2 kg.** Plywood is stiff, cheap, and about half the weight of acrylic.
18. **RPLIDAR A1 under the deck, head centred.** Cargo can't block it and the whole deck stays usable. The four posts block about 15° in total, all at the same distance, so they are easy to filter out.
19. **Lidar motor sunk into the body.** This lowers the deck by 20 mm compared with standoffs, and lets the lidar see lower obstacles.

### Inside

20. **One central bay with two levels: battery below, boards above.** The heavy battery stays low and central.
21. **Battery slides out through a rear door.** It can be swapped with Buddy on the floor and loaded. A bottom hatch would mean flipping it over.
22. **The roof lifts off with the lidar, fan and deck.** The boards can then be reached in one step.
23. **Microcontroller updates go through the Raspberry Pi over USB.** Changing code shouldn't mean opening Buddy.
24. **9-axis IMU at the exact centre, beside the ESP32.** On the spin axis, turning in place adds no false acceleration. Its compass is ignored, because the motors disturb it.
25. **3-cell lithium battery and 37 mm geared motors.** Enough torque for a full load, and roughly 3 hours at 15 W.

### Cooling

26. **One filtered fan in the roof blows air in.** The Pi's own cooler only warms the air around it, so the bay needs fresh air. Blowing in pushes air out of every gap; sucking out would pull unfiltered dust in through them.
27. **Air leaves at the front, through a duct.** Rear vents were rejected because air would skip the motor driver by leaving through the battery doorway. Vents all around would let in more dust with little gain. The duct stops air swirling between the two walls.

### Model

28. **Collision shapes are simple solids; looks are separate.** Simple shapes are faster and more stable to simulate.
29. **Friction: 0.75 for wheels, 0.1 for casters, 0.4 for the rest.** The wheel value is about the average of tile, wood and low carpet.
30. **Technical style in dark grey, black and orange (scheme B).** Schemes A and C remain available.
31. **Work happens on `main`, and versions are git tags.** `v0.1` is the URDF skeleton and `v0.2` its physics. From the finished model on, tags name the part they version, such as `urdf-v1.0`.
32. **Meshes are postponed.** In Gazebo they only improve looks. They become worthwhile once the design has settled or Buddy is 3D printed.

### Controls

33. **Control panel at the rear, above the battery door.** Power button, status LEDs and stop button are together, with room for switches and wiring behind them. All are placeholders for now.
34. **Stop button is a small, flush, red push button.** It suits the panel, and being flush makes it hard to press by accident. A mushroom button was tried and rejected as too big and out of place. The deck was rejected too: cargo could press it and its switch would block the lidar. It should stay pressed until released, cut motor power through the wiring rather than software, and leave the Pi on.
35. **Power button is momentary.** A press asks the Pi to shut down cleanly, because a sudden power cut can corrupt its memory card.
36. **Light ring for overall state; labelled battery, Wi-Fi and fault LEDs for detail.** The LEDs share one colour and are simply on or off, so the label carries the meaning. BATT on = charge is fine, WIFI on = connected, FAULT on = something is wrong.

## Simulation v0

37. **The simulation is its own package, `buddy_gazebo`.** The same robot model can then serve RViz, Gazebo and the real robot.
38. **The simulated floor is given high friction (1.0).** Buddy's own values are meant to decide the grip. To be confirmed once it drives.

41. **Commands use `TwistStamped`.** The Jazzy drive controller accepts nothing else. The watchdog still uses `Twist` and must be changed.
42. **`buddy_bringup` holds the launch files and settings shared by the simulated and real robot.**
43. **The wheels are driven through `ros2_control` and `diff_drive_controller`, not Gazebo's own drive plugin.** The same controller can then run the real robot, with only the hardware plugin changed.
44. **Speeding up and braking are limited to 0.2 m/s², in both directions.** This replaces the 0.5 m/s² in decision 16. It stops an empty Buddy from rocking on its casters, and stays below the 0.26 m/s² at which it tips back. Cost: reaching or stopping from 0.5 m/s takes 2.5 s and about 0.63 m, instead of 1 s and 0.25 m.

Measured so far, standing on a flat floor for 18 simulated seconds: no sliding, shaking or sinking. Buddy leans 0.47° forward onto its front casters, as expected from the 1 mm caster gap (decision 14).

Measured while driving forward and back at 0.5 m/s, with no cargo and the earlier 0.5 m/s² limit:

- Buddy rocks between 0.47° forward and 0.42° back. Speeding up forward, or stopping from reverse, tips it onto the rear caster; it drops forward again afterwards.
- The model's centre of mass is 2 mm ahead of the axle and 78 mm up. By calculation, anything above about 0.26 m/s² tips it back, and the limit was 0.5 m/s².
- With no caster gap the rocking disappears, but the simulated floor is perfectly flat. On a real floor, a rigid caster could then lift a drive wheel.

At 0.2 m/s², an empty Buddy no longer rocks. With 2 kg centred on the deck it still does, because the cargo sits high up.

**Open:** how to stop the rocking with cargo. The gap is still 1 mm.

## Project plan

Set during simulation v0. These cover the whole project, not one part's version.

39. **The goal is an indoor delivery robot.** Someone requests a delivery in a browser; Buddy drives to the pickup, waits to be loaded, delivers, and returns to its dock. Every run is logged and measured. It needs no new sensors, and it gives the navigation software a real job.
40. **Build as much as possible in simulation, then finish with the real robot.** This extends decision 3 to the whole software stack. Starting motor tests on a bench early was considered and rejected. Instead, the wheel PID is tested against a motor model, and the C++ hardware interface against a fake ESP32 node. Risk: real-world problems appear late, so the interfaces must match the real robot's from the start, and simulated results are always labelled as simulated.
