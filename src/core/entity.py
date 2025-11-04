import numpy as np
import moderngl

class Entity:
    def __init__(self, ctx: moderngl.Context, vertices, color=(1.0, 1.0, 1.0)):
        self.ctx = ctx
        self.color = color
        self.vertex_buffer = ctx.buffer(vertices.astype('f4').tobytes())
        self.program = ctx.program(
            vertex_shader='''
                #version 330
                in vec3 in_position;
                uniform mat4 model;
                uniform mat4 view;
                uniform mat4 projection;
                void main() {
                    gl_Position = projection * view * model * vec4(in_position, 1.0);
                }
            ''',
            fragment_shader='''
                #version 330
                uniform vec3 color;
                out vec4 fragColor;
                void main() {
                    fragColor = vec4(color, 1.0);
                }
            '''
        )
        self.vao = ctx.vertex_array(
            self.program,
            [(self.vertex_buffer, '3f', 'in_position')]
        )
        self.model = np.eye(4, dtype=np.float32)

    def draw(self, view, projection):
        self.program['model'].write(self.model.tobytes())
        self.program['view'].write(view.tobytes())
        self.program['projection'].write(projection.tobytes())
        self.program['color'].value = self.color
        self.vao.render()

    def update(self):
        pass  # por ahora no hacemos nada