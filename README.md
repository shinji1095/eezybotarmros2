# eezybotarm ROS2

ROS 2 package for EEZYbotARM MK1 and MK2.

## Included
- URDF models for MK1/MK2
- Meshes and RViz profiles
- ROS 2 nodes:
  - `path_planner`
  - `position_limiter`
  - `ebamk2_IK`
  - `ebamk2_motors_values`
  - `motors_limiter`
  - `ebamk2_FK`
  - `ebamk2_physical_2_visual`

## EEZYbotARM MK2 size and unit
- ROS/URDF unit is SI (`meter`, `radian`).
- This model is kept at real-size scale (`mesh scale = 1.0`).
- Measured mesh bounding-box sizes (MK2):
  - `base_link.STL`: `0.162 x 0.091 x 0.057 m`
  - `link_1.STL`: `0.086 x 0.080 x 0.071 m`
  - `link_2.STL`: `0.047 x 0.159 x 0.033 m`
  - `link_3.STL`: `0.213 x 0.055 x 0.028 m`
- Kinematics constants are `L2=150`, `L3=150` (mm domain in control math), consistent with desktop-arm size.

If the model looks too small in RViz2, it is usually a view/grid issue, not model scale.

## Build
```bash
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install
source install/setup.bash
```

## Required packages
If missing, install these ROS 2 packages:

```bash
sudo apt update
sudo apt install -y \
  ros-jazzy-rviz2 \
  ros-jazzy-rviz-default-plugins \
  ros-jazzy-robot-state-publisher \
  ros-jazzy-joint-state-publisher \
  ros-jazzy-joint-state-publisher-gui \
  ros-jazzy-xacro
```

## Launch
### MK1 visualization
```bash
ros2 launch eezybotarm rviz1.launch.py
```

### MK2 visualization
```bash
ros2 launch eezybotarm rviz2.launch.py
```

### MK2 integrated pipeline
```bash
ros2 launch eezybotarm ntdb_mk2.launch.py
```

## Bridge-related options
`ntdb_mk2.launch.py` supports optional bridge flags:

```bash
ros2 launch eezybotarm ntdb_mk2.launch.py enable_rosbridge:=true enable_tf_web:=true
```

Notes:
- `enable_rosbridge:=true` requires `rosbridge_server` installed in the environment.
- `enable_tf_web:=true` requires `tf2_web_republisher` installed in the environment.
- Serial I/O hardware bridge is environment-specific; `rosserial_python` is ROS1-only and is not used.

## Quick topic test
In one terminal:
```bash
ros2 launch eezybotarm ntdb_mk2.launch.py
```

In another terminal:
```bash
source /opt/ros/jazzy/setup.bash
source install/setup.bash
ros2 topic pub --once /target_position geometry_msgs/msg/Point '{x: 180.0, y: 20.0, z: 180.0}'
ros2 topic echo --once /motors
ros2 topic echo --once /joint_states
```

## RViz2 troubleshooting (not displayed)
1. Use the correct workspace overlay:
```bash
source /opt/ros/jazzy/setup.bash
source ~/Projects/agri-ros/install/setup.bash
```

2. Confirm `robot_state_publisher` has `robot_description`:
```bash
ros2 param get /robot_state_publisher robot_description
```

3. Confirm topics exist:
```bash
ros2 topic list | rg 'joint_states|tf|tf_static|robot_description'
```

4. In RViz2:
- `Global Options -> Fixed Frame` must be `base_link`
- `Displays -> RobotModel` must be enabled
- If camera is far away, use `Views -> Orbit -> Focal Point` reset near origin

5. If config cache is corrupted, start with a clean RViz session:
```bash
rviz2
```
Then add `RobotModel` manually and set `Description Topic` to `robot_description`.
