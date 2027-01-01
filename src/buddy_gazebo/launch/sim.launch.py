"""Start Gazebo and put buddy in it."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import (
    Command, LaunchConfiguration, PathJoinSubstitution, PythonExpression)
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    model = PathJoinSubstitution(
        [FindPackageShare('buddy_description'), 'urdf', 'buddy.urdf.xacro'])
    world = PathJoinSubstitution(
        [FindPackageShare('buddy_gazebo'), 'worlds',
         [LaunchConfiguration('world'), '.sdf']])
    # -r: start running. -s: no window.
    controllers = PathJoinSubstitution(
        [FindPackageShare('buddy_bringup'), 'config', 'controllers.yaml'])
    flags = PythonExpression(
        ["'-r ' if '", LaunchConfiguration('gui'), "' == 'true' else '-r -s '"])

    return LaunchDescription([
        DeclareLaunchArgument(
            'world', default_value='empty', description='A file in worlds/, without .sdf'),
        DeclareLaunchArgument(
            'gui', default_value='true', choices=['true', 'false'],
            description='Show the Gazebo window'),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(PathJoinSubstitution(
                [FindPackageShare('ros_gz_sim'), 'launch', 'gz_sim.launch.py'])),
            launch_arguments={
                'gz_args': [flags, world],
                'on_exit_shutdown': 'true',
            }.items(),
        ),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{
                'robot_description': ParameterValue(
                    Command(['xacro ', model, ' controllers_file:=', controllers]), value_type=str),
                'use_sim_time': True,
            }],
        ),
        # Dropped from 1 cm, so that it starts clear of the floor
        Node(
            package='ros_gz_sim',
            executable='create',
            arguments=['-topic', 'robot_description', '-name', 'buddy', '-z', '0.01'],
        ),
        Node(
            package='ros_gz_bridge',
            executable='parameter_bridge',
            arguments=['/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock'],
        ),
        # Reports the wheel positions
        Node(
            package='controller_manager',
            executable='spawner',
            arguments=['joint_state_broadcaster'],
        ),
        Node(
           package='controller_manager',
           executable='spawner',
           arguments=['diff_drive_controller']
        ),
        
    ])
