"""Simulated HC-SR04: publishes a distance between 0.05 and 2.0 m."""
import random

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from sensor_msgs.msg import Range


class UltrasonicNode(Node):
    def __init__(self):
        super().__init__('ultrasonic_node')
        self.distance = 1.5
        self.cmd = Twist()
        self.pub = self.create_publisher(Range, 'ultrasonic/range', 10)
        self.create_subscription(Twist, 'cmd_vel', self.on_cmd, 10)
        self.create_timer(0.1, self.tick)

    def on_cmd(self, msg):
        self.cmd = msg

    def tick(self):
        if self.cmd.angular.z != 0.0:
            # turning: sometimes the sensor now faces free space
            if random.random() < 0.08:
                self.distance = random.uniform(0.8, 2.0)
        else:
            # driving forward: the obstacle gets closer
            self.distance -= self.cmd.linear.x * 0.1
        noisy = self.distance + random.uniform(-0.005, 0.005)

        msg = Range()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'ultrasonic_link'
        msg.radiation_type = Range.ULTRASOUND
        msg.field_of_view = 0.26
        msg.min_range = 0.05
        msg.max_range = 2.0
        msg.range = min(max(noisy, 0.05), 2.0)
        self.pub.publish(msg)


def main():
    rclpy.init()
    rclpy.spin(UltrasonicNode())
