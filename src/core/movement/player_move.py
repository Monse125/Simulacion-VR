import pyrr
import pygame

class PlayerMovement:
    """Movimiento del jugador con gravedad y salto básico."""
    def __init__(self, camera, speed=0.05, jump_force=0.2):
        self.camera = camera
        self.speed = speed
        self.jump_force = jump_force
        self.velocity_y = 0.0
        self.on_ground = True
        self.gravity = 0.01
        self.sensitivity = 0.15

    def handle_input(self, keys, mouse_dx, mouse_dy):
        # Rotación con el mouse
        self.camera.yaw -= mouse_dx * self.sensitivity
        self.camera.pitch += mouse_dy * self.sensitivity
        self.camera.pitch = max(-89.0, min(89.0, self.camera.pitch))
        self.camera.update_vectors()

        # 🔹 Para movimiento de jugador, calculamos forward/right HORIZONTALES
        # Solo usamos yaw (ignoramos pitch para el movimiento en el suelo)
        import math
        import numpy as np
        rad_yaw = math.radians(self.camera.yaw)
        
        # Forward horizontal (solo en plano XZ)
        forward_h = np.array([
            math.cos(rad_yaw),  # X
            0.0,                # Y (siempre 0 para movimiento horizontal)
            math.sin(rad_yaw)   # Z
        ], dtype=np.float32)
        
        # Right horizontal (perpendicular a forward_h en plano XZ)
        right_h = np.array([
            math.cos(rad_yaw + math.pi/2),  # X (90 grados a la derecha)
            0.0,                             # Y
            math.sin(rad_yaw + math.pi/2)   # Z
        ], dtype=np.float32)

        # Movimiento horizontal (WASD) - usar numpy array
        direction = np.array([0.0, 0.0, 0.0], dtype=np.float32)
        if keys[pygame.K_w]:
            direction += forward_h * self.speed
        if keys[pygame.K_s]:
            direction -= forward_h * self.speed
        if keys[pygame.K_a]:
            direction += right_h * self.speed
        if keys[pygame.K_d]:
            direction -= right_h * self.speed

        # Aplicar movimiento
        if any([keys[pygame.K_w], keys[pygame.K_s], keys[pygame.K_a], keys[pygame.K_d]]):
            self.camera.position += pyrr.Vector3(direction)

        # Salto
        if keys[pygame.K_SPACE] and self.on_ground:
            self.velocity_y = self.jump_force
            self.on_ground = False

    def update(self):
        """Aplica gravedad y actualiza la posición vertical."""
        self.velocity_y -= self.gravity
        self.camera.position.y -= self.velocity_y

        # Suelo simple (altura -1.6)
        if self.camera.position.y >= -1.6:
            self.camera.position.y = -1.6
            self.on_ground = True
            self.velocity_y = 0.0
