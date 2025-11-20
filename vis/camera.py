import numpy as np
from vispy.scene import cameras

class DeterministicCamera:
    def __init__(self, view, speed: float = 1.0):
        self.view = view
        self.speed = speed
        self.camera = cameras.TurntableCamera(parent=view.scene, fov=45, distance=20)
        view.camera = self.camera
        self.frame_count = 0

    def update(self):
        # Deterministic orbit
        angle = self.frame_count * self.speed * 0.5
        self.camera.azimuth = angle
        self.camera.elevation = 30 + 10 * np.sin(angle * 0.05)
        self.frame_count += 1
        
    def set_speed(self, speed: float):
        self.speed = speed
