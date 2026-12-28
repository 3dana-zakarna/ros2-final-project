"""Says the text received on /speech (prints it if espeak-ng is missing)."""
import shutil
import subprocess

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class SpeakerNode(Node):
    def __init__(self):
        super().__init__('speaker_node')
        self.espeak = shutil.which('espeak-ng')
        self.create_subscription(String, 'speech', self.on_speech, 10)

    def on_speech(self, msg):
        self.get_logger().info(f'Robot says: {msg.data}')
        if self.espeak:
            subprocess.Popen([self.espeak, msg.data])


def main():
    rclpy.init()
    rclpy.spin(SpeakerNode())
