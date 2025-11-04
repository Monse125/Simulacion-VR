# src/core/camera/stereo_camera.py
from .base_camera import BaseCamera
import pyrr

class StereoCamera(BaseCamera):
    """Cámara estéreo para VR, maneja dos ojos (izq/der)."""
    def __init__(self, position=(0, -1.6, 3), yaw=-90.0, pitch=0.0, ipd=0.064):
        super().__init__(position, yaw, pitch)
        self.ipd = ipd  # distancia interpupilar

    def get_eye_view(self, eye="left"):
        offset = (self.ipd / 2.0) * (-1 if eye == "left" else 1)
        eye_pos = self.position + self.right * offset
        target = eye_pos + self.forward
        return pyrr.matrix44.create_look_at(eye_pos, target, self.up, dtype='f4')

    def get_left_view(self):
        return self.get_eye_view("left")

    def get_right_view(self):
        return self.get_eye_view("right")

    def get_projection_matrix(self, aspect_ratio=16/9):
        return pyrr.matrix44.create_perspective_projection(
            60, aspect_ratio, 0.1, 100.0, dtype='f4'
        )

    def get_view_matrix(self):
        """Vista por defecto (ojo izquierdo)."""
        return self.get_left_view()
