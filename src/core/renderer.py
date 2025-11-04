# src/core/renderer.py
class Renderer:
    def __init__(self, ctx):
        self.ctx = ctx
        #self.program = self._load_shaders()

    def render(self, scene, camera):
        view = camera.get_view_matrix()
        proj = camera.get_projection_matrix()
        for entity in scene.entities:
            entity.draw(view, proj)

    def render_eye(self, scene, view_matrix, proj_matrix):
        """Versión usada por el render estereoscópico (usa matrices directas)."""
        for entity in scene.entities:
            entity.draw(view_matrix, proj_matrix)