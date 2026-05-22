# Encounter Bridge

Listens to ROS2 events from the TurtleBot4 and forwards them to the NUC encounter engine via HTTP/websocket.

## Topics
- Subscribes: /roam/stop — bot arrived at a waypoint
- Publishes: /encounter/trigger — encounter confirmed and dispatched
