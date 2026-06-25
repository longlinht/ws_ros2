"""Subscriber node for the simple ROS 2 publisher-subscriber tutorial."""

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String


class StudentListener(Node):
    """Listen for greeting messages on the student chatter topic."""

    def __init__(self):
        """Create the listener node and subscription."""
        super().__init__('listener')
        self.subscription = self.create_subscription(
            String,
            '/student_chatter',
            self.listener_callback,
            10,
        )
        self.get_logger().info('Listener node started')

    def listener_callback(self, msg):
        """Log each received chatter message."""
        self.get_logger().info(f'I heard: "{msg.data}"')


def main(args=None):
    """Run the listener node."""
    rclpy.init(args=args)
    node = StudentListener()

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
