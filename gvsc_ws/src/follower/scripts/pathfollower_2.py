#!/usr/bin/env python
# license removed for brevity
import rospy
from std_msgs.msg import String
import geometry_msgs.msg
from geometry_msgs.msg import Pose, PoseStamped
from geometry_msgs.msg import PoseWithCovarianceStamped, TransformStamped
import Queue
from actionlib_msgs.msg import GoalStatusArray
from move_base_msgs.msg import MoveBaseActionGoal
global goal_pose
global q
q =Queue.Queue()
global move_goal 
global start
start =0
move_goal = MoveBaseActionGoal()
goal_pose = MoveBaseActionGoal()

def callback(msg):
    global goal_pose
    global path_pub
    q.put(msg)#add message to queue.
    goal_pose=msg
    rospy.loginfo("Goal Pose added")
    
def sendgoal(msg):
    global start
    global counter
    #check message status
    
    if counter < 5:
    	counter=counter+1
	return
    if msg.status_list[0].status==3 or msg.status_list[0].status==4: #if goal is done
	rospy.loginfo("status array is 3 ")	
	if not q.empty():
		move_goal.goal.target_pose=q.get()#deque message and send it to move_base
		path_pub.publish(move_goal)
		counter=0#ignore next 5 status messages as they could be duplicates.
    else:
	if start ==0 and not q.empty():
		start=1
		rospy.loginfo("Goal Pose sent")	
		move_goal.goal.target_pose=q.get()#deque message and send it to move_base
		path_pub.publish(move_goal)
def listener():
    rospy.Subscriber("/goal_pose",PoseStamped,callback)
    rospy.Subscriber("/move_base/status",GoalStatusArray,sendgoal)

def talker():

    # Publishes path to /move_base_simple/goal topic
    global path_pub
    path_pub = rospy.Publisher('/move_base/goal', MoveBaseActionGoal, queue_size=10)

   

if __name__ == '__main__':
    try:

        global counter
        counter = 5

        global new_point
        new_point = False

        # Initializes ROS node
        rospy.init_node('Follower_queue', anonymous=True)

        rospy.loginfo("Node Intializied")

        talker()
        listener()

        # Sample Rate
        rate = rospy.Rate(20) # 10hz

        rospy.spin()

            



    except rospy.ROSInterruptException:
        pass
