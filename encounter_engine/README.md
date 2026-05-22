# Encounter Engine

Python service running on the NUC. Handles encounter logic when the bot stops at a waypoint.

## Flow
1. Receives waypoint event from ROS2 bridge
2. Rolls RNG to determine encounter type/rarity
3. Requests OAK-D snapshot from Jetson snapshot server
4. Sends snapshot to Ollama for AI scene description
5. Pushes encounter card to webapp via websocket
