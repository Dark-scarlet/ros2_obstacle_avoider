import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist

class ObstacleAvoider(Node):
    def __init__(self):
        super().__init__('obstacle_avoider')
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)
        self.subscriber_ = self.create_subscription(LaserScan, 'scan', self.laser_callback, 10)
        self.get_logger().info('Obstacle Avoider Node Started!')

    def laser_callback(self, msg):
        move = Twist()
        front = min(min(msg.ranges[0:15]), min(msg.ranges[-15:]))
        if front < 0.5:
            self.get_logger().info('Obstacle ahead! Turning...')
            move.angular.z = 0.5
        else:
            move.linear.x = 0.2
        self.publisher_.publish(move)

def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoider()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
