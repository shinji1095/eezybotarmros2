from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription(
        [
            DeclareLaunchArgument("baud", default_value="57600"),
            DeclareLaunchArgument("port", default_value="/dev/ttyUSB0"),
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
                output="screen",
            ),
        ]
    )
