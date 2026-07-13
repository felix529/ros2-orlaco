import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, PointCloud2
import message_filters

class SensorFusionNode(Node):
    def __init__(self):
        super().__init__('sensor_fusion_node')
        
        # 1. Subscribe to the topics (ensure QoS profiles match your drivers)
        self.camera_sub = message_filters.Subscriber(self, Image, '/orlaco_cam/image_rect')
        self.lidar_sub = message_filters.Subscriber(self, PointCloud2, '/livox/lidar')
        
        # 2. Setup the ApproximateTime Synchronizer
        # queue_size: How many messages to hold while waiting for a match
        # slop: Maximum time difference (in seconds) allowed between messages
        self.ts = message_filters.ApproximateTimeSynchronizer(
            [self.camera_sub, self.lidar_sub], 
            queue_size=10, 
            slop=0.01  # 50ms tolerance
        )
        self.ts.registerCallback(self.sync_callback)

    def sync_callback(self, image_msg, lidar_msg):
        # Calculate precise time difference for debugging
        time_diff = abs(
            (image_msg.header.stamp.sec + image_msg.header.stamp.nanosec * 1e-9) - 
            (lidar_msg.header.stamp.sec + lidar_msg.header.stamp.nanosec * 1e-9)
        )
        self.get_logger().info(f'Synchronized pair! Time variance: {time_diff:.4f}s')

def main(args=None):
    rclpy.init(args=args)
    node = SensorFusionNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()