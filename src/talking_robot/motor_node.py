"""Simulated motors: turns cmd_vel into wheel rotation and robot motion."""
import math

import rclpy
from geometry_msgs.msg import TransformStamped, Twist
from rclpy.node import Node
from sensor_msgs.msg import JointState
from tf2_ros import TransformBroadcaster

WHEEL_RADIUS = 0.04
WHEEL_SEPARATION = 0.23
DT = 0.05


class MotorNode(Node):
    def __init__(self):
        super().__init__('motor_node')
        self.cmd = Twist()
        self.x = self.y = self.yaw = 0.0
        self.left = self.right = 0.0
        self.joint_pub = self.create_publisher(JointState, 'joint_states', 10)
        self.tf = TransformBroadcaster(self)
        self.create_subscription(Twist, 'cmd_vel', self.on_cmd, 10)
        self.create_timer(DT, self.tick)

    def on_cmd(self, msg):
        self.cmd = msg

    def tick(self):
        v, w = self.cmd.linear.x, self.cmd.angular.z
        self.left += (v - w * WHEEL_SEPARATION / 2) / WHEEL_RADIUS * DT
        self.right += (v + w * WHEEL_SEPARATION / 2) / WHEEL_RADIUS * DT
        self.yaw += w * DT
        self.x += v * math.cos(self.yaw) * DT
        self.y += v * math.sin(self.yaw) * DT
        stamp = self.get_clock().now().to_msg()

        joints = JointState()
        joints.header.stamp = stamp
        joints.name = ['left_wheel_joint', 'right_wheel_joint']
        joints.position = [self.left, self.right]
        self.joint_pub.publish(joints)

        t = TransformStamped()
        t.header.stamp = stamp
        t.header.frame_id = 'odom'
        t.child_frame_id = 'base_footprint'
        t.transform.translation.x = self.x
        t.transform.translation.y = self.y
        t.transform.rotation.z = math.sin(self.yaw / 2)
        t.transform.rotation.w = math.cos(self.yaw / 2)
        self.tf.sendTransform(t)


def main():
    rclpy.init()
    rclpy.spin(MotorNode())
