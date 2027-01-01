# Architecture

This describes **v1 of the URDF model**. The reasons behind it are in [DECISIONS.md](DECISIONS.md).

## Packages

| Package | Contains |
|---|---|
| `buddy_description` | The robot model. It knows nothing about worlds or launching a simulator |
| `buddy_gazebo` | Worlds, and the launch file that starts Gazebo and adds Buddy |
| `buddy_bringup` | Launch files and settings shared by the simulated and real robot. So far: the drive controller's settings, and PS4 driving |
| `buddy_safety` | The `cmd_vel` watchdog. Not connected to the simulation yet |

`sim.launch.py` starts Gazebo, publishes the model, spawns it, and passes Gazebo's clock to ROS, so that every node uses simulated time. It also starts two controllers: `diff_drive_controller`, which turns velocity commands into wheel speeds and wheel positions into odometry, and `joint_state_broadcaster`, which reports the wheel positions.

PS4 commands are published on `/cmd_vel`. They don't reach the drive controller yet, because the watchdog between them isn't connected.

## Layout

From top to bottom:

| Level | Contains |
|---|---|
| Deck | Cargo, up to 2 kg |
| Gap under the deck | Lidar, fan grille and filter |
| Roof | Lifts off with the deck, lidar and fan |
| Bay, upper level | Raspberry Pi, ESP32, IMU, motor driver, power converter |
| Bay, lower level | Battery, between the two drive motors |
| Rear of the shell | Control panel, with the battery door below it |
| Under the body | Wheels and casters |

## Cooling

```
roof filter → fan → Raspberry Pi → motor driver → bay slots → duct → front of the shell
```

The fan blows in, so air pushes out through any other gaps and keeps dust from being drawn in.

## Frames

Axes follow REP-103: x forward, y left, z up. Every frame points the same way as `base_link` when the wheels are at zero.

```
base_footprint
└── base_link
    ├── left_wheel_link          turns
    ├── right_wheel_link         turns
    ├── left_motor_link
    ├── right_motor_link
    ├── front_left_caster_link
    ├── front_right_caster_link
    ├── rear_caster_link
    ├── bumper_link              looks only
    ├── lights_link              looks only
    ├── shell_trim_link          looks only
    ├── shell_screws_link        looks only
    ├── control_panel_link
    ├── power_button_link        looks only
    ├── battery_led_link         looks only
    ├── wifi_led_link            looks only
    ├── fault_led_link           looks only
    ├── stop_button_link         looks only
    ├── labels_link              looks only
    ├── electronics_bay_link
    ├── duct_link
    ├── battery_link             slides out in the service view
    ├── rear_door_link           opens in the service view
    ├── board_tray_link
    │   ├── imu_link
    │   ├── esp32_link
    │   ├── raspberry_pi_link
    │   ├── motor_driver_link
    │   └── converter_link
    └── roof_link                lifts off in the service view
        ├── deck_link
        │   └── deck_screws_link looks only
        ├── fan_link
        ├── filter_link
        ├── grille_link
        └── lidar_link
```

Positions in millimetres from `base_footprint`:

| Frame | x | y | z | Origin |
|---|---|---|---|---|
| `base_footprint` | 0 | 0 | 0 | On the floor, below the robot's centre |
| `base_link` | 0 | 0 | 20 | Centre of the body's underside |
| `left_wheel_link`, `right_wheel_link` | 0 | ±145 | 40 | Centre of the wheel |
| `left_motor_link`, `right_motor_link` | 0 | ±95 | 47 | Centre of the motor |
| `front_left_caster_link`, `front_right_caster_link` | 121 | ±70 | 13.5 | Centre of the ball |
| `rear_caster_link` | -140 | 0 | 13.5 | Centre of the ball |
| `electronics_bay_link`, `duct_link` | 0 | 0 | 20 | Same as `base_link` |
| `bumper_link`, `lights_link`, `shell_trim_link`, `shell_screws_link` | 0 | 0 | 20 | Same as `base_link` |
| `control_panel_link`, `power_button_link`, `battery_led_link`, `wifi_led_link`, `fault_led_link`, `stop_button_link`, `labels_link` | 0 | 0 | 20 | Same as `base_link` |
| `battery_link` | 0 | 0 | 35 | Centre of the battery's underside |
| `rear_door_link` | -171 | 56 | 20 | On the hinge line |
| `board_tray_link` | 0 | 0 | 80 | Centre of the tray's top |
| `imu_link` | 0 | 0 | 82 | Centre of the IMU, on the spin axis |
| `esp32_link` | 0 | -29 | 86.5 | Centre of the board |
| `raspberry_pi_link` | 0 | 48 | 90 | Centre of the board |
| `motor_driver_link` | 70 | 10 | 92.5 | Centre of the board |
| `converter_link` | 67.5 | -32.5 | 87.5 | Centre of the board |
| `roof_link` | 0 | 0 | 120 | Centre of the roof's top |
| `deck_link`, `deck_screws_link` | 0 | 0 | 173 | Centre of the deck's top, where cargo sits |
| `fan_link` | 0 | 62 | 112 | Centre of the fan |
| `filter_link`, `grille_link` | 0 | 62 | 120 | On the roof, above the fan |
| `lidar_link` | 0 | 0 | 141 | Where the scan plane meets the spin axis |

The sizes behind these numbers are in [`dimensions.xacro`](../src/buddy_description/urdf/dimensions.xacro), and the weights in [`masses.xacro`](../src/buddy_description/urdf/masses.xacro). Update this table when they change.

`odom` and `map` are not in the URDF. They will come from the drive and mapping software.
