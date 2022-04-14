#!/usr/bin/env python
# license removed for brevity
import rospy
from std_msgs.msg import String
import geometry_msgs.msg
from geometry_msgs.msg import Pose, PoseStamped
from geometry_msgs.msg import PoseWithCovarianceStamped, TransformStamped
import time
from actionlib_msgs.msg import GoalStatusArray
from move_base_msgs.msg import MoveBaseActionGoal
global robot_pose
global position_pub 
global flag
robot_pose = PoseWithCovarianceStamped()

def callback(msg):
    global flag
    if flag ==1:#should i ignore this mesage?
	flag =0	#ignore this message and return
	return
    global robot_pose
    global position_pub
    robot_pose = msg
    rospy.loginfo("robot Pose updated")
    

def listener():
    rospy.Subscriber("/amcl_pose",PoseWithCovarianceStamped,callback)

def talker():

    # Publishes path to /move_base_simple/goal topic
    global position_pub
    position_pub = rospy.Publisher('/initialpose', PoseWithCovarianceStamped, queue_size=10)

   

if __name__ == '__main__':
    
    try:
	
        # Initializes ROS node
        rospy.init_node('anti_drift_node', anonymous=True)

        rospy.loginfo("Node Intializied")

        talker()
        listener()

        # Sample Rate
        rate = rospy.Rate(1) # 1 every 10 seconds
	old_pose = PoseWithCovarianceStamped() # local reference to last positon
	counter =0;
        while(True):
	    time.sleep(5)#sleep x seconds
#if the pose is different, update it and do nothing
            if old_pose.pose.pose.position.x != robot_pose.pose.pose.position.x or old_pose.pose.pose.position.y != robot_pose.pose.pose.position.y:
	    	old_pose=robot_pose
		counter=0
	    	continue
	    else:
		flag=1# indicate that we should ignore the next amcl_pose message
		counter+=1
		if counter >=50:
		    Exit()
		old_pose.header.stamp = rospy.Time.now()
	    	position_pub.publish(old_pose)
            	rospy.loginfo("publishing position due to idling")
	    

            



    except rospy.ROSInterruptException:
        pass
