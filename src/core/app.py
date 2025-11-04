# src/core/app.py
import pygame
import moderngl
from core.renderer import Renderer
from core.scene import Scene

from core.camera.mono_camera import MonoCamera
from core.camera.stereo_camera import StereoCamera

from core.movement.dev_move import DevMovement
from core.movement.player_move import PlayerMovement

MODO = "DEV" # "DEV"  O "PLAY"

class App:
    def __init__(self, width=1280, height=720):
        """ --- Inicialización de ventana y contexto --- """
        pygame.init()
        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MAJOR_VERSION, 3)
        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MINOR_VERSION, 3)
        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_PROFILE_MASK, pygame.GL_CONTEXT_PROFILE_CORE)

        self.screen = pygame.display.set_mode((width, height), pygame.OPENGL | pygame.DOUBLEBUF)

        pygame.mouse.set_visible(False)
        pygame.event.set_grab(True)

        self.ctx = moderngl.create_context()
        self.ctx.enable(moderngl.DEPTH_TEST)
        self.clock = pygame.time.Clock()

        # --- Subsistemas principales ---
        self.scene = Scene(self.ctx)
        self.renderer = Renderer(self.ctx)

        # --- Modos iniciales ---
        self.camera_mode = "mono"   # "mono" o "stereo"
        self.control_mode = MODO

        # --- Instancias iniciales ---
        self.camera = MonoCamera()
        if self.control_mode == "DEV":
            self.movement = DevMovement(self.camera)
        elif self.control_mode == "PLAY":
            self.movement = PlayerMovement(self.camera)

        # Establecer título inicial
        self._update_window_title()

        self.running = True #Bucle ON

    # BUCLE PRINCIPAL
    def run(self, scene=None):
        """Inicia el loop principal. Si se pasa `scene`, lo usa;
        en caso contrario usa `self.scene` creado en el constructor.
        """
        if scene:
            self.scene = scene

        while self.running:
            self.handle_input()
            self.update()
            self.render()

            pygame.display.flip()
            self.clock.tick(60)

    #EVENTOS Y TECLAS 
    def handle_input(self):
        # Procesar eventos de ventana
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.event.set_grab(False)
                    pygame.mouse.set_visible(True)
                    self.running = False
                elif event.key == pygame.K_1:
                    self.switch_camera_mode("mono")
                elif event.key == pygame.K_2:
                    self.switch_camera_mode("stereo")
                elif event.key == pygame.K_TAB:
                    self.switch_control_mode()

        # 🔹 leer teclas después de procesar eventos
        pygame.event.pump()  # <--- fuerza actualización del estado del teclado
        keys = pygame.key.get_pressed()
        mx, my = pygame.mouse.get_rel()

        self.movement.handle_input(keys, mx, my)
        self.movement.update()

    #Actualización estado de escena
    def update(self):
        self.scene.update()

    # Dibujo con MODERNGL
    def render(self):
        width, height = self.screen.get_size()
        self.ctx.clear(0.53, 0.81, 0.92, 1.0)
        self.ctx.enable(moderngl.DEPTH_TEST)

        if self.camera_mode == "stereo":
            half_width = width // 2
            proj = self.camera.get_projection_matrix(aspect_ratio=half_width / height)

            # Ojo izquierdo
            self.ctx.viewport = (0, 0, half_width, height)
            self.renderer.render_eye(self.scene, self.camera.get_left_view(), proj)

            # Ojo derecho
            self.ctx.viewport = (half_width, 0, half_width, height)
            self.renderer.render_eye(self.scene, self.camera.get_right_view(), proj)

        else:
            proj = self.camera.get_projection_matrix(aspect_ratio=width / height)
            view = self.camera.get_view_matrix()
            self.ctx.viewport = (0, 0, width, height)
            self.renderer.render(self.scene, self.camera)

    def switch_camera_mode(self, mode):
        """Alterna entre cámara mono y estéreo sin perder orientación.
        Solo cambia la cámara, NO el modo de control (dev/player)."""
        if mode == self.camera_mode:
            return  # Ya está en ese modo, no hacer nada
        
        current_pos = self.camera.position
        current_yaw = self.camera.yaw
        current_pitch = self.camera.pitch

        if mode == "stereo":
            self.camera = StereoCamera(position=current_pos, yaw=current_yaw, pitch=current_pitch)
            self.camera_mode = "stereo"
        elif mode == "mono":
            self.camera = MonoCamera(position=current_pos, yaw=current_yaw, pitch=current_pitch)
            self.camera_mode = "mono"

        # Actualizar el sistema de movimiento para usar la nueva cámara
        # pero mantener el MISMO modo de control
        self._sync_movement_to_camera()
        
        # Actualizar título de ventana según modo actual
        self._update_window_title()


    def switch_control_mode(self):
        """Alterna entre movimiento dev (noclip) y player.
        Solo cambia el control, NO la cámara (mono/stereo)."""
        if self.control_mode == "DEV":
            self.movement = PlayerMovement(self.camera)
            self.control_mode = "PLAY"
        else:
            self.movement = DevMovement(self.camera)
            self.control_mode = "DEV"
        
        # Actualizar título de ventana
        self._update_window_title()


    def _sync_movement_to_camera(self):
        """Reinstancia el sistema de movimiento para la cámara actual.
        Mantiene el modo de control (dev/player) sin cambiar."""
        if self.control_mode == "DEV":
            self.movement = DevMovement(self.camera)
        else:
            self.movement = PlayerMovement(self.camera)
    
    
    def _update_window_title(self):
        """Actualiza el título de la ventana según el modo actual."""
        camera_text = "Estéreo" if self.camera_mode == "stereo" else "Mono"
        control_text = "Creador" if self.control_mode == "DEV" else "Jugador"
        pygame.display.set_caption(f"Simulación VR — {camera_text} | Modo {control_text}")