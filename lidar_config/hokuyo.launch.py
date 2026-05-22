from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='urg_node2',
            executable='urg_node2_node',
            name='hokuyo',
            parameters=[{
                'serial_port': '/dev/hokuyo',
                'frame_id': 'laser_frame',
                'publish_intensity': False,
            }],
            remappings=[('/scan', '/scan')]
        )
    ])
