# ros2-final-project
ROS 2 Final Project – Robot Design and Development
# TalkBot – AI-Powered Mobile Robot

## 1. Project Information

- **Course:** ROS 2
- **Project Title:** TalkBot – AI-Powered Obstacle Detection Robot
- **Instructor:** Qais

### Team Members
- Dana Zakarneh – 202411434
- Sarah Saaydeh – 202411043
- Hala Qasrawi – 202410833

## 2. Project Description

TalkBot is an AI-powered, two-wheeled mobile robot developed using ROS 2.

The robot is designed to move autonomously, detect obstacles in its surroundings, and avoid collisions.

It also integrates an AI Chatbot API to generate intelligent spoken messages. Using Text-to-Speech (TTS), the robot converts AI-generated text into speech and plays it through a speaker.

The robot can speak and provide information, but it cannot listen to people or receive voice commands. Communication is one-way, from the robot to people.

## 3. Main Features

- Two-wheel differential drive movement.
- Obstacle detection using distance sensors.
- Autonomous obstacle avoidance.
- AI-generated spoken messages.
- Text-to-Speech (TTS).
- Audio output through a speaker.
- ROS 2-based control and communication.

## 4. Hardware Components

- Raspberry Pi.
- Two DC motors.
- Motor driver.
- Robot wheels and chassis.
- Ultrasonic distance sensor.
- Speaker.
- Battery.
- Caster Wheel.

## 5. Software and Technologies

- ROS 2
- Python
- URDF / Xacro
- RViz2
- Gazebo
- AI Chatbot API
- Text-to-Speech (TTS)
- Git and GitHub

## 6. Project Architecture

The robot consists of several main software components:

- **Sensor Node:** Reads obstacle distance measurements.
- **Control Node:** Processes sensor data and controls robot movement.
- **Motor Node:** Sends movement commands to the motors.
- **AI Node:** Connects to the AI Chatbot API and generates spoken messages.
- **TTS Component:** Converts generated text into speech.

## 7. Project Goals

To develop a functional mobile robot that combines autonomous obstacle detection and avoidance with AI-powered spoken communication using ROS 2.

## 8. Project Status

Currently in the initial planning and design phase.


