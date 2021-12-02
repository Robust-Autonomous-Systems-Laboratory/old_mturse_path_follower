# README #

This README would normally document whatever steps are necessary to get your application up and running.

### What is this repository for? ###

* Quick summary
* Version
* [Learn Markdown](https://bitbucket.org/tutorials/markdowndemo)

### How do I get set up? ###
This is a full guide for how to connect and start up jackal 1, as of 11/16/2021. It will include how to ssh in to the robot, navigate to the correct files to create a map,
how to save the map, and how to configure the leader follower system to look at the same map. Conversion and path following is the same as we did in simulation.
1 confirm velodyne is not plugged into jackal (ethernet)

2 confirm whether or not the router usb is plugged in. if it is, you need to connect your laptop to mtuautonomy after the jackal starts.
Else
confirm your laptop is connected to mtuopen.

3 turn on jackal.
you can confirm that the jackal is working, when you can connect the ps4 controller (by hiting the ps button on the controller) the jackal takes ~20 seconds before you can connect to it
with this controller.
Lb and Rb are speed modifiers, one needs to be pressed in order for you to move it with the left analog stick.

4 ssh -X administrator@141.219.120.40 (mtu open) or ssh -X administrator@192.168.0.100
NOTE:-X is so we can get visuals from things like rviz.

5 pass: jackal1@admin
NOTE: now you should be ssh'd into the jackal. some key folders are ~/path_follower/gvsc_ws/src/jackal/jackal_navigation/launch as this is where all our launch files are located. 
~/path_follower/gvsc_ws/src/follower/scripts are where the scripts are located.

6 plug in the velodyne lidar (ethernet)

7 type lidarconfig

8 cd ~/path_follower/gvsc_ws/src/jackal/jackal_navigation/launch

9 roslaunch mapper.launch 

10 drive the jackal around. 
NOTE: where ever the jackal started up is 0 0 on the map. so if you drive the robot away from the lab, it will be off in space at wherever we are located relative to the jackals turn on point.
you should also be able to observe the map being generated. 

11 when satisfied with the map, save it. in a seperate terminal (you will need to ssh again) rosrun map_server map_save -f mapname
NOTE we are calling our map mapname in this example.

12 ctrl x+c the terminal running mapper.launch

13 gedit path_follower.launch

14 ctrl f .yaml, this line should be replace to point to the mapname.yaml file.

15 save

16 roslaunch path_follower.launch 

17 now you are able to record a bag file from the leaders perspective, rosbag record -o bagname.bag /amcl_pose 

18 navigate the jackal and stop recording when path is complete

19 we need to convert the bag to waypoints. open a third terminal and navigate to ~/path_follower/gvsc_ws/src/follower/scripts. python rosbag_to_waypoints.py in one terminal rosbag record -o bagnameconverted.bag -a
in another terminal rosbag play bagname.bag

20 wait till the bag is done being converted, and stop recording when the bagname.bag is finished.

21 kill the script and python path_follower.py

22 rosbag play bagnameconverted.bag 

23 the jackal shall now be following the path it believes that the leader has taken.

### Contribution guidelines ###

* Writing tests
* Code review
* Other guidelines

### Who do I talk to? ###

* Repo owner or admin
* Other community or team contact