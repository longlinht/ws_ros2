"""Publisher node for the simple ROS 2 publisher-subscriber tutorial."""

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String


class StudentTalker(Node):
    """Publish a greeting message on the student chatter topic."""

    def __init__(self):
        """Create the talker node, publisher, and periodic timer."""
        super().__init__('talker')
        self.publisher_ = self.create_publisher(String, '/student_chatter', 10)
        self.counter = 0
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info('Talker node started')

    def timer_callback(self):
        """Publish one numbered greeting message."""
        self.counter += 1
        msg = String()
        msg.data = f'Hello RoboCup students #{self.counter}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')


def main(args=None):
    """Run the talker node."""
    rclpy.init(args=args)
    node = StudentTalker()

    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
