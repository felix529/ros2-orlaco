import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node

def launch_setup(context, *args, **kwargs):

    pkg_share = get_package_share_directory('orlaco_wrapper')

    camera_config_arg = LaunchConfiguration('camera_config').perform(context)

    camera_info_path = os.path.join(
        pkg_share,
        'config',
        camera_config_arg
    )

    params_file = os.path.join(pkg_share, 'params', 'params.yaml')

    robot_description = {
    'robot_description': Command([
        'xacro ',
        os.path.join(pkg_share, 'urdf', 'orlaco_cam.urdf.xacro')
    ])
}

    return [
        Node(
            package='gscam',
            executable='gscam_node',
            name='orlaco_cam',
            parameters=[
                params_file,
                {
                    'camera_info_url': 'file://' + camera_info_path
                }
            ],
            remappings=[
                ('/camera/image_raw', '/orlaco_cam/image_raw'),
                ('/camera/camera_info', '/orlaco_cam/camera_info'),
            ]
        ),

        Node(
        package='image_proc',
        executable='rectify_node',
        name='orlaco_rectify',
        remappings=[
            ('image', '/orlaco_cam/image_raw'),
            ('camera_info', '/orlaco_cam/camera_info'),
            ('image_rect', '/orlaco_cam/image_rect'),
        ]
        ),

        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            parameters=[robot_description],
        )
    ]


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'camera_config',
            default_value='orlaco_emos_120.yaml',
        ),

        OpaqueFunction(function=launch_setup)
    ])