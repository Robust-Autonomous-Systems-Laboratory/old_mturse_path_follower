#!/bin/sh

if [ -n "$DESTDIR" ] ; then
    case $DESTDIR in
        /*) # ok
            ;;
        *)
            /bin/echo "DESTDIR argument must be absolute... "
            /bin/echo "otherwise python's distutils will bork things."
            exit 1
    esac
fi

echo_and_run() { echo "+ $@" ; "$@" ; }

echo_and_run cd "/home/administrator/path_follower/gvsc_ws/src/follow_waypoints"

# ensure that Python install destination exists
echo_and_run mkdir -p "$DESTDIR/home/administrator/path_follower/gvsc_ws/install/lib/python2.7/dist-packages"

# Note that PYTHONPATH is pulled from the environment to support installing
# into one location when some dependencies were installed in another
# location, #123.
echo_and_run /usr/bin/env \
    PYTHONPATH="/home/administrator/path_follower/gvsc_ws/install/lib/python2.7/dist-packages:/home/administrator/path_follower/gvsc_ws/build/lib/python2.7/dist-packages:$PYTHONPATH" \
    CATKIN_BINARY_DIR="/home/administrator/path_follower/gvsc_ws/build" \
    "/usr/bin/python2" \
    "/home/administrator/path_follower/gvsc_ws/src/follow_waypoints/setup.py" \
     \
    build --build-base "/home/administrator/path_follower/gvsc_ws/build/follow_waypoints" \
    install \
    --root="${DESTDIR-/}" \
    --install-layout=deb --prefix="/home/administrator/path_follower/gvsc_ws/install" --install-scripts="/home/administrator/path_follower/gvsc_ws/install/bin"
