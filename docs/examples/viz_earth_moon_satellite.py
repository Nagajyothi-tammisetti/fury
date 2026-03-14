"""
Earth–Moon–Satellite animation example using FURY.
"""

import numpy as np
from fury import window, actor

scene = window.Scene()

earth = actor.sphere(centers=np.array([[0, 0, 0]]), radii=1)
moon = actor.sphere(centers=np.array([[3, 0, 0]]), radii=0.3)
satellite = actor.sphere(centers=np.array([[2, 0, 0]]), radii=0.1)

scene.add(earth)
scene.add(moon)
scene.add(satellite)

showm = window.ShowManager(scene)

angle = 0

def timer_callback(_obj, _event):
    global angle
    angle += 2

    moon.SetPosition(3*np.cos(np.radians(angle)), 3*np.sin(np.radians(angle)), 0)
    satellite.SetPosition(2*np.cos(np.radians(angle*3)), 2*np.sin(np.radians(angle*3)), 0)

    showm.render()

showm.add_timer_callback(True, 30, timer_callback)
showm.start()
