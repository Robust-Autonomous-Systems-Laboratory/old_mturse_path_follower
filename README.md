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
5. catkin_make
6. source devel/setup.bash
7. roslaunch jackal_gazebo jackal_world.launch config:=front_laser
8. Open 3 new terminals for a total of four
9. Repeat steps 3,4, and 6 for each of the new terminals
10. Use the newly created terminals to launch the following commands:
    10.1. roslaunch jackal_navigation amcl_demo.launch
    10.2. roslaunch jackal_viz view_robot.launch config:=localization
    10.3. rosrun follower path_follower.py
11. Open a new terminal. At this point you should have a total of 5
12. cd path_follower
13. cd gvsc_ws
14. rosbag play 2021.~.bag


### Contribution guidelines ###

* Writing tests
* Code review
* Other guidelines

### Who do I talk to? ###

* Repo owner or admin
* Other community or team contact