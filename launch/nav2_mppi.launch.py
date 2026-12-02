"""Nav2 navigation servers (MPPI controller) for the Clearpath A200 in simulation.

Starts controller, planner, behavior and bt_navigator servers plus a lifecycle manager.
It does NOT start map_server, AMCL or the map->odom transform: you already run those.

Usage:
  ros2 launch nav2_mppi.launch.py params_file:=/path/to/nav2_mppi_params.yaml
"""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from nav2_common.launch import RewrittenYaml


def generate_launch_description():
    namespace = LaunchConfiguration("namespace")
    params_file = LaunchConfiguration("params_file")

    # Wrap the params file in the robot namespace so keys match /a200_0000/<node>
    configured_params = RewrittenYaml(
        source_file=params_file,
        root_key=namespace,
        param_rewrites={},
        convert_types=True,
    )

    # Clearpath nodes publish TF on <ns>/tf, so Nav2 must use the same topics
    remappings = [("/tf", "tf"), ("/tf_static", "tf_static")]

    nav_nodes = [
        ("controller_server", "nav2_controller", "controller_server"),
        ("planner_server", "nav2_planner", "planner_server"),
        ("behavior_server", "nav2_behaviors", "behavior_server"),
        ("bt_navigator", "nav2_bt_navigator", "bt_navigator"),
    ]

    actions = [
        DeclareLaunchArgument("namespace", default_value="a200_0000"),
        DeclareLaunchArgument(
            "params_file", default_value="nav2_mppi_params.yaml"
        ),
    ]

    for name, package, executable in nav_nodes:
        actions.append(
            Node(
                package=package,
                executable=executable,
                name=name,
                namespace=namespace,
                output="screen",
                parameters=[configured_params],
                remappings=remappings,
            )
        )

    actions.append(
        Node(
            package="nav2_lifecycle_manager",
            executable="lifecycle_manager",
            name="lifecycle_manager_navigation",
            namespace=namespace,
            output="screen",
            parameters=[
                {
                    "use_sim_time": True,
                    "autostart": True,
                    "node_names": [
                        "controller_server",
                        "planner_server",
                        "behavior_server",
                        "bt_navigator",
                    ],
                }
            ],
        )
    )

    return LaunchDescription(actions)
