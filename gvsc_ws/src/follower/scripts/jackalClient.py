#!/usr/bin/env python2.7
#Tyler Hansen 2/15/2022
#tphansen

import socket
import rospy
import rospkg
from std_msgs.msg import String
import geometry_msgs.msg
from geometry_msgs.msg import Pose, PoseStamped
from geometry_msgs.msg import PoseWithCovarianceStamped, TransformStamped

import sys
#create socket, call it s
s=socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
host = '192.168.0.101'
port = 7758      
#host and port targets

	
import StringIO

global buffer 
buffer = StringIO.StringIO()
global goal_pose

goal_pose = PoseStamped()
def talker():
	global path_pub
   	# Publishes path to /move_base_simple/goal topic
	path_pub = rospy.Publisher('/goal_pose', PoseStamped, queue_size=1)

if __name__ == '__main__':
	print("attempting to connect to",host,":",port,"\n")
	#attempt sending a message to the server	   
	msg="qotd"#make a message
	print("message = ",msg)
	data=msg.encode('utf-8')#encode it
	s.sendto(data,(host, port))#send it to server
	rospy.init_node('server_to_waypoints')
	talker()
	rate = rospy.Rate(10) # 10hz
	while True:

		data = s.recv(1024)#wait to receive data from server
		rospy.loginfo("Message received from server")
		#print("i received this = ",data,"\n")
		goal_pose.deserialize(data)
		path_pub.publish(goal_pose)#send message to topic
		# Initializes ROS node
		


            

