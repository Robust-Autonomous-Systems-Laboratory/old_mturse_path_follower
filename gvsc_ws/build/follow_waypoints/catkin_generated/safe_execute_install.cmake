execute_process(COMMAND "/home/administrator/path_follower/gvsc_ws/build/follow_waypoints/catkin_generated/python_distutils_install.sh" RESULT_VARIABLE res)

if(NOT res EQUAL 0)
  message(FATAL_ERROR "execute_process(/home/administrator/path_follower/gvsc_ws/build/follow_waypoints/catkin_generated/python_distutils_install.sh) returned error code ")
endif()
