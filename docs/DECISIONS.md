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
