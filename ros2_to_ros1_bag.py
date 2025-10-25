#!/usr/bin/env python3
import rosbag
import rclpy
from rosbag2_py import SequentialReader, StorageOptions, ConverterOptions
from rclpy.serialization import deserialize_message
from rosidl_runtime_py.utilities import get_message
import rospy

def convert_ros2_to_ros1(input_bag, output_bag):
    # ROS2 bag を読む設定
    storage_options = StorageOptions(
        uri=input_bag,
        storage_id='sqlite3'   # rosbag2 のデフォルト
    )
    converter_options = ConverterOptions('', '')
    reader = SequentialReader()
    reader.open(storage_options, converter_options)

    # ROS2 bag に含まれるトピックと型を取得
    topics_and_types = reader.get_all_topics_and_types()
    topic_type_map = {t.name: t.type for t in topics_and_types}
    print("ROS2 topics:", topic_type_map)

    # ROS1 bag を書き込み用にオープン
    bag = rosbag.Bag(output_bag, 'w')

    # 全メッセージを順次変換
    while reader.has_next():
        (topic, data, t) = reader.read_next()
        typename = topic_type_map[topic]
        try:
            msg_type = get_message(typename)  # ROS2の型
            msg = deserialize_message(data, msg_type)
            # ROS1のbagに書き込み
            bag.write(topic, msg, rospy.Time.from_sec(t.nanoseconds * 1e-9))
        except Exception as e:
            print(f"⚠️ Skipped {topic} ({typename}): {e}")

    bag.close()
    print(f"✅ Converted {input_bag} → {output_bag}")


if __name__ == '__main__':
    import sys
    if len(sys.argv) != 3:
        print("Usage: python3 ros2_to_ros1_bag.py <input_ros2_bag> <output_ros1_bag>")
        sys.exit(1)

    rclpy.init()
    convert_ros2_to_ros1(sys.argv[1], sys.argv[2])
    rclpy.shutdown()
#!/usr/bin/env python3
import rosbag
import rclpy
from rosbag2_py import SequentialReader, StorageOptions, ConverterOptions
from rclpy.serialization import deserialize_message
from rosidl_runtime_py.utilities import get_message
import rospy

def convert_ros2_to_ros1(input_bag, output_bag):
    # ROS2 bag を読む設定
    storage_options = StorageOptions(
        uri=input_bag,
        storage_id='sqlite3'   # rosbag2 のデフォルト
    )
    converter_options = ConverterOptions('', '')
    reader = SequentialReader()
    reader.open(storage_options, converter_options)

    # ROS2 bag に含まれるトピックと型を取得
    topics_and_types = reader.get_all_topics_and_types()
    topic_type_map = {t.name: t.type for t in topics_and_types}
    print("ROS2 topics:", topic_type_map)

    # ROS1 bag を書き込み用にオープン
    bag = rosbag.Bag(output_bag, 'w')

    # 全メッセージを順次変換
    while reader.has_next():
        (topic, data, t) = reader.read_next()
        typename = topic_type_map[topic]
        try:
            msg_type = get_message(typename)  # ROS2の型
            msg = deserialize_message(data, msg_type)
            # ROS1のbagに書き込み
            bag.write(topic, msg, rospy.Time.from_sec(t.nanoseconds * 1e-9))
        except Exception as e:
            print(f"⚠️ Skipped {topic} ({typename}): {e}")

    bag.close()
    print(f"✅ Converted {input_bag} → {output_bag}")


if __name__ == '__main__':
    import sys
    if len(sys.argv) != 3:
        print("Usage: python3 ros2_to_ros1_bag.py <input_ros2_bag> <output_ros1_bag>")
        sys.exit(1)

    rclpy.init()
    convert_ros2_to_ros1(sys.argv[1], sys.argv[2])
    rclpy.shutdown()
