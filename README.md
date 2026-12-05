# Husky A200 – Nav2 MPPI Navigation

Implementation of Nav2's Model Predictive Path Integral (MPPI) controller on a Clearpath Husky A200 in Gazebo Fortress using ROS 2 Humble.
The simulation runs headlessly to reduce computational overhead, with RViz2 used for navigation and trajectory visualization.

<img width="666" height="586" alt="Screenshot from 2026-12-03 12-27-35" src="https://github.com/user-attachments/assets/19cf6a6e-4e7f-4ea2-9ed9-0b9af01edef0" />

## Environment

- **OS:** Ubuntu 22.04
- **ROS:** ROS 2 Humble
- **Simulator:** Gazebo Fortress
- **Robot:** Clearpath Husky A200
- **Controller:** Nav2 MPPI
- **Visualization:** RViz2

## Demo

![Husky MPPI Navigation](media/mppi_trajectories.png)

## Setup & Execution

### 1. Launch simulation

```bash
ros2 launch headless_huskey headless_sim.launch.py
```

### 2. Verify controllers

```bash
ros2 control list_controllers \
  -c /a200_0000/controller_manager
```

Ensure `joint_state_broadcaster` and `platform_velocity_controller` are active.

### 3. Publish map-to-odom transform

```bash
ros2 run tf2_ros static_transform_publisher \
  --frame-id map \
  --child-frame-id odom \
  --ros-args \
  -r __ns:=/a200_0000 \
  -r /tf:=tf \
  -r /tf_static:=tf_static
```

### 4. Start map server

```bash
ros2 run nav2_map_server map_server --ros-args -p yaml_filename:=$HOME/clearpath/map.yaml -p use_sim_time:=true -r __ns:=/a200_0000
```

Activate the map server:

```bash
 ros2 run nav2_lifecycle_manager lifecycle_manager --ros-args -p autostart:=true -p node_names:="['map_server']" -p use_sim_time:=true -r __ns:=/a200_0000 -r __node:=lifecycle_manager_map
```

### 5. Launch RViz2

```bash
ros2 launch nav2_bringup rviz_launch.py \
  namespace:=a200_0000 \
  use_namespace:=True
```

## Project Structure

```text
launch/     - Simulation and navigation launch files
config/     - Robot and Nav2 configurations
worlds/     - Gazebo environments
maps/       - Occupancy grid maps
rviz/       - RViz configurations
media/      - Screenshots and demonstrations
```

ros2 launch nav2_bringup rviz_launch.py   namespace:=a200_0000   use_namespace:=True   rviz_config:=/home/opola/nav2_mppi_visualiser.rviz 

ros2 launch $HOME/clearpath/nav2_mppi.launch.py params_file:=$HOME/clearpath/nav2.yaml


## Notes

- Gazebo runs without its graphical interface to reduce resource consumption.
- Navigation uses a pre-generated occupancy grid map.
- No 2D LiDAR or SLAM is currently used.
- The static `map → odom` transform assumes aligned map and odometry frames.
