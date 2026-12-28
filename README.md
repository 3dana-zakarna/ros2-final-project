# Smart Talking Mobile Robot with Obstacle Avoidance

**Course:** ROS 2 – Final Project | **Instructor:** Dr. Qais

## Team: Robotics Engineers
- Sara Saayda – 202411043
- Dana Zakarna – 202411434
- Hala Qasrawi – 202410833

## Description
A two-wheeled mobile robot that moves around a room, detects obstacles with an
ultrasonic sensor, avoids them, and speaks pre-programmed messages through a
speaker. Built with ROS 2 and Python.

## Features
- Two-wheel differential drive
- Obstacle detection and avoidance
- Voice messages through a speaker

## Hardware
Raspberry Pi 4, HC-SR04 ultrasonic sensor, 2 DC motors with wheels,
motor driver, speaker, battery, caster wheel.

## Software
- ultrasonic_node: simulated distance sensor
- control_node: decides to drive or turn
- motor_node: moves the robot in RViz2
- speaker_node: says the messages
- Gazebo world with one launch file

## Run
    cd ~/ros2_ws
    colcon build --packages-select talking_robot
    source install/setup.bash
    ros2 launch talking_robot robot.launch.py
    ros2 launch talking_robot gazebo.launch.py
