# Buddy

An indoor autonomous mobile robot: a round, vacuum-style base with a flat deck that carries 1–2 kg. Built on ROS 2 Jazzy.

**Status:** v1, building the URDF model step by step. The skeleton is nearly done; physics and appearance come next, then Gazebo simulation.

## Design so far

| Part | Value |
|---|---|
| Body | Round, 360 mm across, 100 mm tall, 20 mm off the floor |
| Drive | Two 80 × 30 mm wheels, 290 mm apart, on a centred axle |
| Casters | Three 25 mm balls: two in front, one at the rear |
| Deck | 360 mm across, 173 mm above the floor, on four posts |
| Lidar | RPLIDAR A1, centred under the deck, scanning at 141 mm |
| Inside | Central bay for the battery and electronics |

All dimensions are in [`dimensions.xacro`](src/buddy_description/urdf/dimensions.xacro).

## Packages

- `buddy_description`: the robot model and an RViz viewer
- `buddy_safety`: `cmd_vel_watchdog`, which stops the robot when commands stop arriving

## View the model

```bash
source /opt/ros/jazzy/setup.bash
colcon build
source install/setup.bash
ros2 launch buddy_description view.launch.py
```

## More

- [Decisions](docs/DECISIONS.md)
- [Problems an AMR must solve](docs/PROBLEMS.md)
