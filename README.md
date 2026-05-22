# turtlebot4-home

A personal robotics project built around the TurtleBot4, running a home automation + gamification system across a NUC, Jetson AGX Orin, and the TurtleBot4 itself.

## Features
- 🌐 **Webapp** — control panel for the bot (NUC, ports 8083+)
- 🤖 **Autonomous roaming** — Nav2-based wanderer with scheduled dispatch
- 🎮 **Encounter system** — gamified events triggered at roam stops (w/ Ollama AI descriptions)
- 📡 **Hokuyo LiDAR** — USB Hokuyo replacing stock RPLidar
- 🧠 **AI integration** — OAK-D snapshots processed by Ollama on Jetson

## Architecture

```
TurtleBot4          NUC (192.168.86.177)       Jetson (192.168.86.86)
-----------         --------------------        ----------------------
Nav2 + ROS2   <-->  Webapp + Encounter     <-->  Ollama / ComfyUI
Hokuyo LiDAR        Engine (Python)              OAK-D Snapshot Server
OAK-D Camera        Scheduler (APScheduler)      Open WebUI
```

## Repo Structure

```
turtlebot4-home/
├── webapp/              # Web control panel (Flask or FastAPI)
├── ros2_nodes/
│   ├── wanderer/        # Autonomous roaming node
│   └── encounter_bridge/ # ROS2 <-> NUC event bridge
├── encounter_engine/    # Encounter logic, RNG, card generation
├── lidar_config/        # Hokuyo urg_node2 config + udev rules
└── docs/                # Architecture notes, setup guides
```

## Hardware
- TurtleBot4 (Standard)
- Intel NUC i5
- Jetson AGX Orin 64GB
- Luxonis OAK-D
- Hokuyo USB LiDAR

## Setup
See [`docs/setup.md`](docs/setup.md) for full installation instructions.
