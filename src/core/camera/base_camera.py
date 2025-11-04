#src/core/camera/base_camera.py
import pyrr
import math

class BaseCamera:
    """Clase base para cámaras. Maneja posición y orientación en el espacio 3D."""
    def __init__(self, position=(0, -1.6, 3), yaw=-90.0, pitch=0.0):
        self.position = pyrr.Vector3(position)
        self.yaw = yaw
        self.pitch = pitch

        # Vectores direccionales
        self.forward = pyrr.Vector3([0, 0, -1])
        self.right = pyrr.Vector3([1, 0, 0])
        self.up = pyrr.Vector3([0, 1, 0])

        self.update_vectors()

    def update_vectors(self):
        """Actualiza los vectores de dirección según yaw/pitch."""
        rad_yaw = math.radians(self.yaw)
        rad_pitch = math.radians(self.pitch)

        fx = math.cos(rad_yaw) * math.cos(rad_pitch)
        fy = math.sin(rad_pitch)
        fz = math.sin(rad_yaw) * math.cos(rad_pitch)

        self.forward = pyrr.vector.normalize(pyrr.Vector3([fx, fy, fz]))
        world_up = pyrr.Vector3([0, 1, 0])
        self.right = pyrr.vector.normalize(pyrr.vector3.cross(self.forward, world_up))
        self.up = pyrr.vector.normalize(pyrr.vector3.cross(self.right, self.forward * -1))
