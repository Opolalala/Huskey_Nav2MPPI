# Husky (A200) headless sim: ROS 2 Humble + Gazebo Fortress + Nav2 MPPI
Runs Husky A200 with headless Gazebo Fortress(due to low resources) and implements Nav2 Model Predictive Path Controller (MPPI) a variant of MPC on the gazebo world office.sdf. Due to  low computation processes and problems with gpu rendering, map has been created with map.pgm, map.yaml and no 2d lidar on robot.yaml

## 1. Launch the simulation (headless, no Gazebo GUI)
ros2 launch headless_huskey/headless_sim.launch.py 

## 2. Check the controllers are active
```bash
source /opt/ros/humble/setup.bash
ros2 control list_controllers -c /a200_0000/controller_manager
```

Expected: `joint_state_broadcaster` and `platform_velocity_controller`, both `active`.

## 3. Teleop with the keyboard

```bash
source /opt/ros/humble/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -r cmd_vel:=/a200_0000/cmd_vel
```

Install if missing: `sudo apt install ros-humble-teleop-twist-keyboard`

 ## 4. Publish transform from map to odom to get odom to base link
 ros2 run tf2_ros static_transform_publisher --frame-id map --child-frame-id odom --ros-args -p use_sim_time:=true -r /tf_static:=tf_static -r /tf:=tf -r __ns:=/a200_0000

## 5. Run map server and keep it active on lifecycle manager
ros2 run nav2_map_server map_server --ros-args -p yaml_filename:=$HOME/clearpath/map.yaml -p use_sim_time:=true -r __ns:=/a200_0000
ros2 run nav2_lifecycle_manager lifecycle_manager --ros-args -p autostart:=true -p node_names:="['map_server']" -p use_sim_time:=true -r __ns:=/a200_0000 -r __node:=lifecycle_manager_map

## 6. Visualise on Rviz2
ros2 launch nav2_bringup rviz_launch.py namespace:=a200_0000 use_namespace:=True

