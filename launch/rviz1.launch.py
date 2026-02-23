from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    model_arg = DeclareLaunchArgument("model", default_value="ebamk1a.urdf")

    model_path = PathJoinSubstitution([FindPackageShare("eezybotarm"), "urdf", LaunchConfiguration("model")])
    rviz_config = PathJoinSubstitution([FindPackageShare("eezybotarm"), "urdf1.rviz"])

    robot_description = ParameterValue(Command(["xacro ", model_path]), value_type=str)

    return LaunchDescription(
        [
            model_arg,
            Node(
                package="joint_state_publisher_gui",
                executable="joint_state_publisher_gui",
                name="joint_state_publisher_gui",
            ),
            Node(
                package="robot_state_publisher",
                executable="robot_state_publisher",
                name="robot_state_publisher",
                parameters=[{"robot_description": robot_description}],
            ),
            Node(
                package="rviz2",
                executable="rviz2",
                name="rviz2",
                arguments=["-d", rviz_config],
                output="screen",
            ),
        ]
    )
