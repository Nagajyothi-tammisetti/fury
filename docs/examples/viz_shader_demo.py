"""
Shader Demo for Fury Showcase
"""

from fury import window, actor

scene = window.Scene()

cube = actor.box()
scene.add(cube)

showm = window.ShowManager(scene)
showm.initialize()

showm.start()
