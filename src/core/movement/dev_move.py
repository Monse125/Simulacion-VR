import pyrr
import math
import pygame

class DevMovement:
    """Movimiento libre (noclip) para modo desarrollador."""
    def __init__(self, camera, speed=0.07, sensitivity=0.15):
        self.camera = camera
        self.speed = speed
        self.sensitivity = sensitivity

    def handle_input(self, keys, mouse_dx, mouse_dy):
        # Rotación con el mouse
        self.camera.yaw -= mouse_dx * self.sensitivity
        self.camera.pitch += mouse_dy * self.sensitivity
        self.camera.pitch = max(-89.0, min(89.0, self.camera.pitch))
        self.camera.update_vectors()

        # Movimiento con teclas (WASD + SPACE + SHIFT)
        if keys[pygame.K_w]:
            self.camera.position += self.camera.forward * self.speed
        if keys[pygame.K_s]:
            self.camera.position -= self.camera.forward * self.speed
        if keys[pygame.K_a]:
            self.camera.position += self.camera.right * self.speed
        if keys[pygame.K_d]:
            self.camera.position -= self.camera.right * self.speed
        if keys[pygame.K_SPACE]:
            self.camera.position += self.camera.up * self.speed
        if keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]:
            self.camera.position -= self.camera.up * self.speed

    def update(self):
        pass  # No hay física en modo libre
