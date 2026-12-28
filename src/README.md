# Smart Talking Robot with Obstacle Avoidance
Students: (names and IDs)

A robot that moves around a room, avoids obstacles and says what it is doing.

## Build (put this folder in ~/ros2_ws/src)
    cd ~/ros2_ws
    rosdep install --from-paths src --ignore-src -y
    colcon build --packages-select talking_robot
    source install/setup.bash

## Run
    ros2 launch talking_robot display.launch.py   # move the wheel joints with sliders
    ros2 launch talking_robot robot.launch.py     # full demo with simulated sensor

Optional voice: sudo apt install espeak-ng
