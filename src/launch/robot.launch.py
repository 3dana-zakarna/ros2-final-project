import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    share = get_package_share_directory('talking_robot')
    with open(os.path.join(share, 'urdf', 'talking_robot.urdf')) as f:
        urdf = f.read()
    nodes = [Node(package='talking_robot', executable=n, output='screen')
             for n in ('ultrasonic_node', 'control_node', 'motor_node', 'speaker_node')]
    return LaunchDescription(nodes + [
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': urdf}]),
        Node(package='rviz2', executable='rviz2',
             arguments=['-d', os.path.join(share, 'rviz', 'robot.rviz')]),
    ])
