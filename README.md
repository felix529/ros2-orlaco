# AMT Orlaco Wrapper
This ROS 2 package is build to publish the data feed of Orlaco Emos industrial cameras as ROS 2 topics `/orlaco_cam/camera_info` and `/orlaco_cam/image_raw` using the package gscam2.

## Prerequisites
* ROS 2 Humble
* [gscam2](https://github.com/clydemcqueen/gscam2)
* (to configure the Orlaco Emos camera: [OCC](https://github.com/Codemonkey1973/OCC))

## Installation
### gscam2
```
sudo apt install ros-humble-gscam
```
### orlaco_wrapper

```
cd ~/ros2_ws/src
```
```
git clone https://git.rwth-aachen.de/amt/amt-ros2-orlaco.git
```
```
cd ..
```
```
colcon build --symlink-install --packages-up-to orlaco_wrapper
```
## Use orlaco_wrapper
First make sure to set the correct port in the [params.yaml](/orlaco_wrapper/src/params/params.yaml#L4) file! Then launch with:
```
ros2 launch orlaco_wrapper orlaco.launch.py
```

## Configuring Orlaco Emos camera

Use the [OCC repository](https://github.com/Codemonkey1973/OCC) to change the IP config or other configurations of the Orlaco Emos camera.

To use on Ubuntu run `make` in the downloaded OCC folder. Then in the OCC folder you can use the following commands:

Read all registers of camera under given IP address:
```
./occ -R : -i [IP address of camera]
```
Write value to specific register, e.g. to change the IP address:
```
./occ -w [register index]=[value] -i [IP address of camera]
```
For any other commands, help yourself with:
```
./occ -h
```
