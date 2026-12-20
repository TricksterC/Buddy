# Decisions

1. **Indoor robot (house, college floor), so no GPS.**
2. **Sensors: 2D lidar, IMU, wheel encoders. No camera for now.** Each covers another's weakness; a camera adds complexity that navigation doesn't need yet.
3. **Build bottom-up, in the order in PROBLEMS.md, starting in simulation.** The simulator provides rows 0 and 6a, so the software can exist before any parts are bought.
4. **Map = permanent saved map + live obstacle layer.** A moved chair shouldn't permanently change the map.
5. **Wheel speed: closed-loop PID on encoder feedback, with stall detection.** Carpet, slopes and battery sag are all corrected without detecting their cause.
6. **Software = many small programs that pass data to each other.** A crash in one doesn't take down all of them. Risk: integration complexity, so each program needs a clear interface.
