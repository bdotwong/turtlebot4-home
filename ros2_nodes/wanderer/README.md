# Wanderer Node

ROS2 node that navigates the TurtleBot4 to random reachable waypoints using Nav2.

## Behavior
1. Requests the current costmap from Nav2
2. Picks a random free cell within range
3. Sends a NavigateToPose action goal
4. On arrival, publishes a /roam/stop event for the encounter bridge
5. Waits N seconds, then picks the next goal
