# README #

This README would normally document whatever steps are necessary to get your application up and running.

### What is this repository for? ###

* Quick summary
* Version
* [Learn Markdown](https://bitbucket.org/tutorials/markdowndemo)

### How do I get set up? ###

1. Go to the Home directory
2. git clone https://LeaderFollower@bitbucket.org/MTURSE/path_follower.git
3. cd path_follower
4. cd gvsc_ws
5. cd src
6. git clone https://github.com/clearpathrobotics/LMS1xx.git
7. git clone https://github.com/jackal/jackal_simulator.git
8. git clone https://github.com/jackal/jackal.git
9. git clone https://LeaderFollower@bitbucket.org/DataspeedInc/velodyne_simulator.git
10. git clone https://github.com/ros-drivers/pointgrey_camera_driver.git
11. git clone https://github.com/jackal/jackal_desktop.git
12. cd ..
13. catkin_make

## How do I Launch the path_follower? ###

1. Open a terminal
2. cd path_follower
3. cd gvsc_ws
4. source devel/setup.bash
5. roslaunch jackal_gazebo jackal_world.launch config:=front_laser
6. Open 3 new terminals for a total of four
7. Repeat steps 3,4, and 6 for each of the new terminals
8. Use the newly created terminals to launch the following commands:
    8.1. roslaunch jackal_navigation amcl_demo.launch
    8.2. roslaunch jackal_viz view_robot.launch config:=localization
    8.3. rosrun follower path_follower.py
9. Open a new terminal. At this point you should have a total of 5
10. cd path_follower
11. cd gvsc_ws
12. rosbag play 2021.~.bag


### Contribution guidelines ###

* Writing tests
* Code review
* Other guidelines

### Who do I talk to? ###

* Repo owner or admin
* Other community or team contact