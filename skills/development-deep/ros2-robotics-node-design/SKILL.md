---
name: ros2-robotics-node-design
description: "Use when: ROS 2 robot software architecture and QoS."
license: MIT
---

# Ros2 Robotics Node Design

Category: embedded

## When to use

ROS 2 robot software architecture and QoS. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Nodes
- Topics
- Sensors
- Real-time needs

## Steps

1. Nodes single responsibility with lifecycle management.
2. QoS profiles: sensor data best-effort, commands reliable.
3. TF tree frames published consistently with timestamps.
4. Parameter files per robot variant in launch descriptions.
5. rosbag2 recording for debugging field issues.
6. Simulation Gazebo integration before hardware tests.

## Outputs

- ROS 2 graph with QoS matched to data types.

## Limits and pitfalls

- QoS mismatch silently drops messages between nodes.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
