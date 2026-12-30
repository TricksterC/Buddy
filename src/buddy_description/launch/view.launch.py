"""Show the buddy model in RViz, with sliders for any movable joints."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    share = FindPackageShare('buddy_description')
    model = PathJoinSubstitution([share, 'urdf', 'buddy.urdf.xacro'])
    rviz_config = PathJoinSubstitution([share, 'rviz', 'view.rviz'])

    return LaunchDescription([
        DeclareLaunchArgument(
            'colors', default_value='B', choices=['A', 'B', 'C'],
            description='Colour scheme'),
        DeclareLaunchArgument(
            'service_view', default_value='false',
            description='Add sliders that open the rear door, roof and battery tray'),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{
                'robot_description': ParameterValue(
                    Command([
                        'xacro ', model,
                        ' service_view:=', LaunchConfiguration('service_view'),
                        ' colors:=', LaunchConfiguration('colors')]), value_type=str),
            }],
        ),
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            arguments=['-d', rviz_config],
        ),
    ])
