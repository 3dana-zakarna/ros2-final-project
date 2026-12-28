"""Reads the distance and decides: drive forward or stop and turn."""
import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from sensor_msgs.msg import Range
from std_msgs.msg import String


class ControlNode(Node):
    def __init__(self):
        super().__init__('control_node')
        self.declare_parameter('stop_distance', 0.30)
        self.declare_parameter('clear_distance', 0.50)
        self.avoiding = None
        self.cmd_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.speech_pub = self.create_publisher(String, 'speech', 10)
        self.create_subscription(Range, 'ultrasonic/range', self.on_range, 10)

    def on_range(self, msg):
        stop = self.get_parameter('stop_distance').value
        clear = self.get_parameter('clear_distance').value
        # two limits, so the robot does not switch back and forth
        if msg.range < stop:
            avoiding = True
        elif msg.range > clear or self.avoiding is None:
            avoiding = False
        else:
            avoiding = self.avoiding

        if avoiding != self.avoiding:
            text = 'Obstacle ahead, turning' if avoiding else 'The way is clear'
            self.speech_pub.publish(String(data=text))
            self.avoiding = avoiding

        cmd = Twist()
        if avoiding:
            cmd.angular.z = 1.0
        else:
            cmd.linear.x = 0.15
        self.cmd_pub.publish(cmd)


def main():
    rclpy.init()
    rclpy.spin(ControlNode())
