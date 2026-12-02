import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import ExecuteProcess, IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node


def generate_launch_description():
    pkg = get_package_share_directory('clearpath_gz')
    shares = [os.path.join(p, 'share') for p in os.getenv('AMENT_PREFIX_PATH').split(':')]
    res_path = os.path.join(pkg, 'worlds') + ':' + ':'.join(shares)

    # Gazebo server only: no GUI process
    server = ExecuteProcess(
        cmd=['ign', 'gazebo', '-s', '-r', '-v', '3', 'office_light.sdf'],
        additional_env={'IGN_GAZEBO_RESOURCE_PATH': res_path,'IGN_GAZEBO_SYSTEM_PLUGIN_PATH': '/opt/ros/humble/lib',},
        output='screen')

    clock = Node(package='ros_gz_bridge', executable='parameter_bridge',
                 name='clock_bridge', output='screen',
                 arguments=['/clock@rosgraph_msgs/msg/Clock[ignition.msgs.Clock'])

    spawn = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([pkg, 'launch', 'robot_spawn.launch.py'])),
        launch_arguments=[('setup_path', os.path.expanduser('~/clearpath/'))])

    # Give the server a few seconds before spawning the robot
    return LaunchDescription([server, clock, TimerAction(period=8.0, actions=[spawn])])
