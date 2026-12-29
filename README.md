# 🤖 Smart Talking Mobile Robot with Obstacle Avoidance

## Robotics Engineers – ROS 2 Project

### 1. Project Overview

The **Smart Talking Mobile Robot** is an educational mobile robot designed to interact with users through speech, visual expressions, and autonomous movement.

The robot uses ultrasonic sensing to detect nearby obstacles and applies obstacle avoidance logic to navigate safely. It also provides educational audio content and displays expressions on its screen to make interaction more engaging.

This project is developed using **ROS 2 Jazzy** and is organized into separate ROS 2 nodes for modularity and easier integration.

### 2. Team Members

- Sara Saayda
- Dana Zakarna
- Hala Qasrawi

### 3. Main Features

- Obstacle detection using an HC-SR04 ultrasonic sensor.
- Differential-drive mobile robot design.
- Obstacle avoidance behavior.
- Voice output through a speaker.
- Display with interactive facial expressions.
- Educational audio playback.
- Modular ROS 2 node architecture.
- 3D robot modeling using URDF.

### 4. Hardware Components

| Component | Function |
|---|---|
| Raspberry Pi 4 | Main processing unit |
| HC-SR04 | Distance measurement |
| DC Motors | Robot movement |
| Motor Driver | Motor control |
| Speaker | Audio output |
| Display | Facial expressions and text |
| Battery | Power supply |
| Caster Wheel | Mechanical support |

### 5. Software and Tools

- Ubuntu 24.04
- ROS 2 Jazzy
- Python
- RViz2
- URDF
- Git and GitHub

### 6. ROS 2 Architecture

The system is designed using separate ROS 2 nodes:

- `ultrasonic_node`: Publishes simulated ultrasonic distance measurements.
- `control_node`: Processes sensor readings and determines robot movement.
- `motor_node`: Handles motor-control commands.
- `speaker_node`: Manages audio playback.
- `display_node`: Controls screen expressions and displayed messages.
- `robot_state_publisher`: Publishes the robot's link and joint transforms.

### 7. Robot Design

The robot is designed with:

- Circular base with an approximate diameter of 26 cm.
- Two driving wheels.
- One rear caster wheel.
- Dedicated links for the ultrasonic sensor, display, and speaker.

The robot's structure is described using a URDF file:

`design/talking_robot.urdf`

The URDF model has been checked successfully using `check_urdf` and visualized in RViz2.

### 8. Repository Structure

```text
Robotics_Engineers_M2/
│
├── design/
│   ├── talking_robot.urdf
│   ├── robot_sketch_top.png
│   ├── robot_sketch_side.png
│   └── STL/
│
├── launch/
│   └── simulation.launch.py
│
├── config/
│   └── talking_robot.rviz
│
├── src/
│   └── ROS 2 packages
│
├── video/
│   └── simulation_video.mp4
│
├── presentation/
│   └── project_presentation.pptx
│
└── README.md
```

### 9. Simulation

The robot model is visualized using RViz2 with ROS 2 Jazzy.

The simulation setup includes:
- Robot model visualization.
- Joint State Publisher GUI.
- Robot State Publisher.
- Joint movement visualization.

### 10. Project Milestones

- **Milestone 1:** Project proposal, team organization, and GitHub setup.
- **Milestone 2:** URDF design, ROS 2 architecture, and RViz2 visualization.
- **Milestone 3:** Gazebo simulation, sensor integration, and wiring.
- **Milestone 4:** Real sensor and motor testing.
- **Milestone 5:** System integration.
- **Milestone 6:** Final demonstration and presentation.

### 11. Future Improvements

- Complete Gazebo simulation.
- Integrate real ultrasonic sensing.
- Implement real motor control.
- Improve voice interaction.
- Test autonomous obstacle avoidance on the physical robot.

---

**Developed by Robotics Engineers**  
ROS 2 Project – 2026
