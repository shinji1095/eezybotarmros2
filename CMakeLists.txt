cmake_minimum_required(VERSION 3.8)
project(eezybotarm)

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(rclpy REQUIRED)
find_package(std_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)

rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/MotorsArray.msg"
)

install(PROGRAMS
  scripts/ebamk2_IK
  scripts/ebamk2_FK
  scripts/ebamk2_motors_values
  scripts/ebamk2_physical_2_visual
  scripts/position_limiter
  scripts/motors_limiter
  scripts/path_planner
  scripts/serial_bridge_adapter
  DESTINATION lib/${PROJECT_NAME}
)

install(DIRECTORY
  config
  launch
  meshes
  urdf
  DESTINATION share/${PROJECT_NAME}
)

install(FILES
  urdf1.rviz
  urdf2.rviz
  README.md
  DESTINATION share/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_cmake_pytest REQUIRED)
  ament_add_pytest_test(test_launch_imports test/test_launch_imports.py)
endif()

ament_export_dependencies(rosidl_default_runtime)
ament_package()
