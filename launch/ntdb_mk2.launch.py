from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import AnyLaunchDescriptionSource
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    pkg_share = FindPackageShare("eezybotarm")
    model_path = PathJoinSubstitution([pkg_share, "urdf", "ebamk2.urdf"])
    limits_config = PathJoinSubstitution([pkg_share, "config", "ntdb_limits.yaml"])
    robot_description = ParameterValue(Command(["xacro ", model_path]), value_type=str)

    enable_rosbridge = LaunchConfiguration("enable_rosbridge")
    enable_tf_web = LaunchConfiguration("enable_tf_web")

    return LaunchDescription(
        [
            DeclareLaunchArgument("baud", default_value="57600"),
            DeclareLaunchArgument("port", default_value="/dev/ttyUSB0"),
            DeclareLaunchArgument("enable_rosbridge", default_value="false"),
            DeclareLaunchArgument("enable_tf_web", default_value="false"),
            Node(
                package="eezybotarm",
                executable="serial_bridge_adapter",
                name="serial_bridge_adapter",
                parameters=[
                    {
                        "bridge_port": LaunchConfiguration("port"),
                        "bridge_baud": LaunchConfiguration("baud"),
                    }
                ],
            ),
            Node(package="eezybotarm", executable="path_planner", name="path_planner"),
            Node(
                package="eezybotarm",
                executable="position_limiter",
                name="position_limiter",
                parameters=[limits_config],
            ),
            Node(package="eezybotarm", executable="ebamk2_IK", name="ik"),
            Node(package="eezybotarm", executable="ebamk2_motors_values", name="motors_values"),
            Node(
                package="eezybotarm",
                executable="motors_limiter",
                name="motors_limiter",
                parameters=[limits_config],
            ),
            Node(package="eezybotarm", executable="ebamk2_FK", name="fk"),
            Node(package="eezybotarm", executable="ebamk2_physical_2_visual", name="physical_2_visual"),
            Node(
                package="robot_state_publisher",
                executable="robot_state_publisher",
                name="robot_state_publisher",
                parameters=[{"robot_description": robot_description}],
            ),
            IncludeLaunchDescription(
                AnyLaunchDescriptionSource(
                    PathJoinSubstitution([FindPackageShare("rosbridge_server"), "launch", "rosbridge_websocket_launch.xml"])
                ),
                condition=IfCondition(enable_rosbridge),
            ),
            Node(
                package="tf2_web_republisher",
                executable="tf2_web_republisher",
                name="tf2_web_republisher",
                condition=IfCondition(enable_tf_web),
            ),
        ]
    )
