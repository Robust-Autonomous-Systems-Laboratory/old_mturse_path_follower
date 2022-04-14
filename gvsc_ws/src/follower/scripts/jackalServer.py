#!/usr/bin/env python2.7
#Tyler Hansen 2/15/2022
#tphansen
import socket
import random
import rospy
import rospkg
from std_msgs.msg import String
import geometry_msgs.msg
from geometry_msgs.msg import Pose, PoseStamped
from geometry_msgs.msg import PoseWithCovarianceStamped, TransformStamped
import StringIO

global buffer 
buffer = StringIO.StringIO()

#the host ip and port #
host = '192.168.0.101'
port=7758

#create a socket with data grams, call it s
global s #socket
addlist = list()#list of clients
global goal_pose
goal_pose = PoseStamped()

def listener():
	rospy.Subscriber("/amcl_pose",PoseWithCovarianceStamped,callback)
#when a amcl_pose message occurs, send it to the jackal
def callback(msg):
	
	#convert from poseWithCovarianceStamped to
	#poseStamped
	goal_pose.header.frame_id = msg.header.frame_id  
	goal_pose.header.seq = msg.header.seq 
	goal_pose.header.stamp.nsecs = msg.header.stamp.nsecs 
	goal_pose.header.stamp.secs = msg.header.stamp.secs 
	goal_pose.pose.position.x = msg.pose.pose.position.x 
	goal_pose.pose.position.y = msg.pose.pose.position.y 
	goal_pose.pose.position.z = msg.pose.pose.position.z 
	goal_pose.pose.orientation.x = msg.pose.pose.orientation.x
	goal_pose.pose.orientation.y = msg.pose.pose.orientation.y 
	goal_pose.pose.orientation.z = msg.pose.pose.orientation.z 
	goal_pose.pose.orientation.w = msg.pose.pose.orientation.w 
	buffer.seek(0)
	goal_pose.serialize(buffer)
	buffer.seek(0)
	output = buffer.read()
	print("about to send out this ",buffer,"\n")
#send message to each follower
	for address in addlist:
		s.sendto(output,address)#send msg to client
		rospy.loginfo("Message sent to client")

if __name__ == '__main__':
#first thing we need to do is set up a server client for the jackals
	# Initializes ROS node
	rospy.init_node('jackal_server')
	s = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

	#bind the host address and port
	print("binding ",host,"and port",port,"\n")
	s.bind((host,port))
	print("listening for messages\n")
	nFollowers=3
	for i in range(nFollowers):
		#wait for a message from a jackal
		data,address=s.recvfrom(1024)
		addlist.append(address)#add them to the list
		print("data received",data)
		message=data.decode('utf-8')#decode message
		print("message received = ",message)#print what it decodes
		print("\nclient address = ",address)#print client address



	

	#set up a listener to amcl_pose
	listener()

	# Sample Rate
	rate = rospy.Rate(20) # 20hz
	#wait for messages to come in
	rospy.spin()

            
