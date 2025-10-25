# ros2_image_saver.py
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import os
from datetime import datetime

class ImageSaver(Node):
    def __init__(self):
        super().__init__('image_saver')
        self.subscription = self.create_subscription(
            Image,
            '/gemini335/color/image_raw',
            self.listener_callback,
            10)
        self.bridge = CvBridge()
        os.makedirs("images", exist_ok=True)

    def listener_callback(self, msg):
        cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        
        # 表示を省略して自動保存
        timestamp = datetime.now().strftime("images/img_%Y%m%d_%H%M%S.jpg")
        cv2.imwrite(timestamp, cv_image)
        print(f"保存: {timestamp}")
        rclpy.shutdown()

def main(args=None):
    rclpy.init(args=args)
    image_saver = ImageSaver()
    rclpy.spin(image_saver)
    image_saver.destroy_node()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    main()