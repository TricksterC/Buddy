"""Drive buddy with a PS4 controller. Publishes /cmd_vel."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    config = PathJoinSubstitution(
        [FindPackageShare('buddy_bringup'), 'config', 'ps4.yaml'])
    # Commands are stamped, so this clock must match the drive controller's
    sim_time = {'use_sim_time': ParameterValue(
        LaunchConfiguration('use_sim_time'), value_type=bool)}

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time', default_value='true', choices=['true', 'false'],
            description='true with Gazebo, false on the real robot'),
        Node(
            package='joy', executable='game_controller_node', name='joy_node',
            parameters=[config],
        ),
        Node(
            package='teleop_twist_joy', executable='teleop_node', name='teleop_node',
            parameters=[config, sim_time],
        ),
    ])
