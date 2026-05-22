# Setup Guide

## NUC Setup
1. Clone repo: git clone https://github.com/YOUR_USERNAME/turtlebot4-home
2. Install webapp deps: cd webapp && pip install -r requirements.txt
3. Install encounter engine deps: cd encounter_engine && pip install -r requirements.txt
4. Start services (or add to systemd)

## TurtleBot4 Setup
1. Copy ros2_nodes/ to the bot
2. Install urg_node2 and apply udev rule from lidar_config/
3. Launch wanderer node

## Jetson Setup
- Ollama already running on :11434
- OAK-D snapshot server already running on :8765
- No additional setup required

## Network
| Host          | IP                | Key Services                         |
|---------------|-------------------|--------------------------------------|
| NUC           | 192.168.86.177    | Webapp, Encounter Engine, Scheduler  |
| Jetson        | 192.168.86.86     | Ollama, ComfyUI, OAK-D Snapshots    |
| TurtleBot4    | 192.168.86.144    | Nav2, ROS2, LiDAR, Camera           |
