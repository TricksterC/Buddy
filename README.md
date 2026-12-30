# Buddy

An indoor autonomous mobile robot: a round, vacuum-style base with a flat deck that carries 1–2 kg. Built on ROS 2 Jazzy.

**Status:** v1, building the URDF model step by step. The skeleton (`v0.1`) and physics (`v0.2`) are done. Appearance is in progress, then comes Gazebo simulation.

| Closed | Opened for service |
|---|---|
| ![Buddy in RViz, closed](docs/images/buddy.png) | ![Buddy in RViz with the roof lifted, rear door open and battery sliding out](docs/images/buddy_open.png) |

The curved walls are still made of flat panels. Smooth meshes come next.

## v1 design so far

| Part | Value |
|---|---|
| Body | Round, 360 mm across, 100 mm tall, 20 mm off the floor |
| Weight | About 4.1 kg empty (estimate), 6.1 kg fully loaded |
| Drive | Two 80 × 30 mm wheels, 290 mm apart, on a centred axle |
| Limits | 0.5 m/s, 0.5 m/s², 0.5 Nm per wheel; flat floors only in v1 |
| Casters | Three 25 mm balls: two in front, one at the rear |
| Deck | 360 mm across, 173 mm above the floor, on four posts |
| Lidar | RPLIDAR A1, centred under the deck, scanning at 141 mm |
| Inside | Central bay: battery below; Raspberry Pi, ESP32, 9-axis IMU and motor driver above |
| Access | Rear door for the battery; the roof lifts off with the lidar, fan and deck |
| Cooling | A filtered fan in the roof blows in; air leaves through a duct at the front |

All dimensions are in [`dimensions.xacro`](src/buddy_description/urdf/dimensions.xacro), and all weights in [`masses.xacro`](src/buddy_description/urdf/masses.xacro).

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

Options for the last command:

- `service_view:=true` adds sliders that open the door, lift the roof and slide out the battery.
- `colors:=A`, `B` or `C` changes the colour scheme. `B` is the default.

## More

- [Architecture and frames](docs/ARCHITECTURE.md)
- [Decisions](docs/DECISIONS.md)
- [Problems an AMR must solve](docs/PROBLEMS.md)
