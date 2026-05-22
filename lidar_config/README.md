# Hokuyo LiDAR Config

Replaces the stock RPLidar with a USB Hokuyo using urg_node2.

## Setup
1. Plug in Hokuyo via USB
2. Run lsusb to confirm model
3. Install udev rule from udev_rules/99-hokuyo.rules
4. Install urg_node2: sudo apt install ros-humble-urg-node2
5. Launch with hokuyo.launch.py

## udev Rule
Gives the Hokuyo a consistent device name /dev/hokuyo.
