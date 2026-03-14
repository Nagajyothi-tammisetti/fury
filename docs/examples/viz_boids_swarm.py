import numpy as np
from fury import window, actor

# number of boids
N = 50

positions = np.random.rand(N, 3) * 10
velocities = (np.random.rand(N, 3) - 0.5) * 0.1

scene = window.Scene()

boids = actor.sphere(centers=positions, colors=(0, 1, 0), radii=0.1)
scene.add(boids)

showm = window.ShowManager(scene)

def update_boids():
    global positions, velocities

    for i in range(N):
        neighbors = positions - positions[i]

        # Cohesion
        center = np.mean(positions, axis=0)
        cohesion = (center - positions[i]) * 0.001

        # Separation
        separation = -np.sum(neighbors / (np.linalg.norm(neighbors, axis=1)[:,None] + 1e-5), axis=0) * 0.0001

        # Alignment
        alignment = np.mean(velocities, axis=0) * 0.01

        velocities[i] += cohesion + separation + alignment

    positions += velocities

    boids.SetPosition(positions)
    

def timer_callback(_obj, _event):
    update_boids()
    showm.render()

showm.add_timer_callback(True, 30, timer_callback)

showm.start()
