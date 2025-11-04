# src/core/camera/mono_camera.py
from .base_camera import BaseCamera
import pyrr

class MonoCamera(BaseCamera):
    """Cámara tradicional de vista única."""
    def __init__(self, position=(0, -1.6, 3), yaw=-90.0, pitch=0.0):
        super().__init__(position, yaw, pitch)

    def get_view_matrix(self):
        return pyrr.matrix44.create_look_at(
            self.position,
            self.position + self.forward,
            self.up,
            dtype='f4'
        )

    def get_projection_matrix(self, aspect_ratio=16/9):
        return pyrr.matrix44.create_perspective_projection(
            60, aspect_ratio, 0.1, 100.0, dtype='f4'
        )
