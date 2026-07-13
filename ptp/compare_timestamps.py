from rosbag2_py import SequentialReader, StorageOptions, ConverterOptions
from rclpy.serialization import deserialize_message
from rosidl_runtime_py.utilities import get_message
import bisect
import numpy as np

bag_path = "/home/messnix/bagfiles/lidar_camera_sync_1"

reader = SequentialReader()
reader.open(
    StorageOptions(uri=bag_path, storage_id="sqlite3"),
    ConverterOptions("", "")
)

topics = reader.get_all_topics_and_types()
type_map = {t.name: t.type for t in topics}

cam_times = []
lidar_times = []

while reader.has_next():
    topic, data, _ = reader.read_next()

    if topic not in ["/orlaco_cam/image_rect", "/livox/lidar"]:
        continue

    msg_type = get_message(type_map[topic])
    msg = deserialize_message(data, msg_type)

    t = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9

    if topic == "/orlaco_cam/image_rect":
        cam_times.append(t)
    else:
        lidar_times.append(t)

lidar_times.sort()

offsets_ms = []

for t_cam in cam_times:
    idx = bisect.bisect_left(lidar_times, t_cam)

    candidates = []
    if idx > 0:
        candidates.append(lidar_times[idx - 1])
    if idx < len(lidar_times):
        candidates.append(lidar_times[idx])

    nearest = min(candidates, key=lambda x: abs(x - t_cam))
    offsets_ms.append((nearest - t_cam) * 1000.0)

offsets_ms = np.array(offsets_ms)

print(f"Camera frames: {len(cam_times)}")
print(f"LiDAR clouds : {len(lidar_times)}")
print()
print(f"Mean offset   : {offsets_ms.mean():.3f} ms")
print(f"Std deviation : {offsets_ms.std():.3f} ms")
print(f"Min offset    : {offsets_ms.min():.3f} ms")
print(f"Max offset    : {offsets_ms.max():.3f} ms")