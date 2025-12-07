---
title: ROS 2 Fundamentals
slug: /ros2-fundamentals
---

# ROS 2 Fundamentals

The Robot Operating System (ROS) is not an operating system in the traditional sense, but rather a flexible framework for writing robot software. It's a collection of tools, libraries, and conventions that aim to simplify the task of creating complex and robust robot behaviors across a wide variety of robotic platforms. **ROS 2** is the successor to the original ROS (now often referred to as ROS 1), engineered to address key limitations and enable more advanced, robust, and industry-ready robotics applications.

## 3.1 What is ROS 2?

ROS 2 is an open-source meta-operating system for robots that provides:
*   **Hardware Abstraction**: Tools to abstract away robot hardware, allowing developers to write high-level code that works across different robots.
*   **Message Passing**: A mechanism for different parts of the robot's software (called "nodes") to communicate with each other.
*   **Package Management**: A structured way to organize robot software into reusable packages.
*   **Tools and Utilities**: A rich ecosystem of tools for visualization, debugging, data logging, and simulation.

**Evolution from ROS 1**:
ROS 2 was a complete re-architecture motivated by the need for:
*   **Improved Quality of Service (QoS)**: Better control over reliability, latency, and throughput of data streams, crucial for real-time applications.
*   **Multi-robot Systems**: Native support for communication across multiple robots.
*   **Real-time Capabilities**: Enhanced determinism, making it suitable for industrial and mission-critical applications.
*   **Security**: Built-in mechanisms for authentication, authorization, and encryption.
*   **Embedded Systems Support**: Better compatibility with resource-constrained devices.
*   **Windows/macOS Support**: Extended platform compatibility beyond Linux.

## 3.2 Core Concepts

Understanding ROS 2 revolves around its communication primitives:
*   **Nodes**: The fundamental building blocks of a ROS 2 system. A node is essentially an executable process that performs a specific task (e.g., a camera driver node, a motor control node, a navigation planning node). Nodes are designed to be modular and reusable.
*   **Topics**: The primary mechanism for **asynchronous, many-to-many communication**. Nodes publish messages to topics, and other nodes subscribe to those topics to receive the messages. This is a broadcast model, ideal for sensor data, odometry, or status updates.
    *   *Example*: A camera node publishes images to a `/camera/image_raw` topic, and an image processing node subscribes to it.
*   **Services**: Used for **synchronous, request/reply communication**. A client node sends a request to a service server node, and the server processes the request and sends back a response. Services are suitable for tasks that require an immediate answer, like querying the state of a component or triggering an action.
    *   *Example*: A client node requests a robot to `stop_motion`, and the service server node responds with `success` or `failure`.
*   **Actions**: Designed for **long-running, preemptable tasks**. Unlike services, actions provide feedback during execution (e.g., progress updates) and allow clients to cancel a goal. An action consists of a goal, feedback, and a result.
    *   *Example*: A navigation node sends a goal to `navigate_to_point`, receives periodic `feedback` on the robot's current position, and gets a final `result` (e.g., `reached_goal`) or can be `preempted`.

## 3.3 ROS 2 Communication (DDS & RMW)

One of the most significant architectural changes in ROS 2 is its communication layer:
*   **Data Distribution Service (DDS)**: ROS 2 leverages DDS as its underlying communication middleware. DDS is an international standard for real-time, high-performance, and scalable data-centric publish-subscribe communication. It handles discovery, serialization, transport, and QoS settings.
*   **ROS Middleware Interface (RMW)**: To make ROS 2 flexible and not tied to a single DDS implementation, the RMW layer provides an abstraction. This means you can swap out the DDS provider (e.g., Fast RTPS, Cyclone DDS, RTI Connext) without changing your ROS 2 application code. This is crucial for meeting different performance and platform requirements.

## 3.4 Workspace and Packages

ROS 2 software is organized into packages and built within a workspace:
*   **Packages**: The smallest unit of organization in ROS 2, containing nodes, libraries, configuration files, message definitions, and build instructions.
*   **Workspace**: A directory containing source code packages. You typically have one or more workspaces where you develop and build your ROS 2 projects.
*   **Colcon**: The primary build tool for ROS 2. It orchestrates the building, testing, and installing of multiple packages in a workspace.
*   **Python Packages**: Python nodes require a `setup.py` file to define package metadata and entry points.
*   **C++ Packages**: C++ nodes use `CMakeLists.txt` for their build instructions.
*   **`package.xml`**: Every ROS 2 package must have a `package.xml` file, which describes the package's name, version, description, maintainers, and dependencies.

## 3.5 Basic ROS 2 Programming

Developing with ROS 2 involves creating nodes that interact using its communication mechanisms.

**Writing a Simple Publisher Node (Python)**:
```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPublisher(Node):
    def __init__(self):
        super().__init__('minimal_publisher')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Hello ROS 2: {self.i}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    minimal_publisher = MinimalPublisher()
    rclpy.spin(minimal_publisher)
    minimal_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

**Writing a Simple Subscriber Node (Python)**:
```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalSubscriber(Node):
    def __init__(self):
        super().__init__('minimal_subscriber')
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    minimal_subscriber = MinimalSubscriber()
    rclpy.spin(minimal_subscriber)
    minimal_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```
**Launch Files**: For orchestrating complex systems with many nodes, parameters, and configurations, ROS 2 uses launch files (typically in Python or XML format). These allow you to start multiple nodes, set parameters, and remap topics with a single command.

## 3.6 Essential ROS 2 Tools

ROS 2 comes with a rich set of command-line tools for development, debugging, and introspection:
*   `ros2 run`: Executes a ROS 2 node from a package.
*   `ros2 topic`: Inspects topics (e.g., `list`, `info`, `echo`, `pub`).
*   `ros2 service`: Inspects services (e.g., `list`, `type`, `call`).
*   `ros2 node`: Inspects nodes (e.g., `list`, `info`).
*   `ros2 param`: Manages node parameters.
*   `rviz2`: A powerful 3D visualization tool for robot models, sensor data, and navigation.
*   `rqt` tools: A suite of GUI tools for introspection and debugging (e.g., `rqt_graph` for visualizing the computational graph).

---

**Key Takeaways:**
*   ROS 2 is a flexible, open-source framework crucial for building complex robot software, offering hardware abstraction, message passing, and a rich toolset.
*   Its core concepts—Nodes (executable processes), Topics (asynchronous data streams), Services (synchronous request/reply), and Actions (long-running, preemptable tasks)—define how components communicate.
*   ROS 2 uses DDS (Data Distribution Service) as its underlying communication middleware, abstracted by the RMW (ROS Middleware Interface) for flexibility and enhanced QoS, security, and real-time capabilities.
*   Development involves organizing code into packages within a workspace, built and managed using the Colcon tool.
*   A comprehensive suite of command-line tools (`ros2 run`, `ros2 topic`, `rviz2`, etc.) supports the entire development lifecycle, from coding to debugging and visualization.
