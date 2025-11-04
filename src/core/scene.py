# src/core/scene.py

import numpy as np
from .entity import Entity

def create_plane(size=10.0):
    s = size / 2
    vertices = np.array([
        [-s, 0, -s],
        [ s, 0, -s],
        [ s, 0,  s],
        [-s, 0,  s],
    ], dtype=np.float32)
    # Dos triángulos
    indices = np.array([0, 1, 2, 0, 2, 3], dtype=np.int32)
    return vertices[indices]

def create_cube(size=1.0):
    s = size / 2
    vertices = np.array([
        # Cara frontal
        [-s,-s, s], [ s,-s, s], [ s, s, s],
        [-s,-s, s], [ s, s, s], [-s, s, s],
        # Cara trasera
        [-s,-s,-s], [ s,-s,-s], [ s, s,-s],
        [-s,-s,-s], [ s, s,-s], [-s, s,-s],
        # Izquierda
        [-s,-s,-s], [-s,-s, s], [-s, s, s],
        [-s,-s,-s], [-s, s, s], [-s, s,-s],
        # Derecha
        [ s,-s,-s], [ s,-s, s], [ s, s, s],
        [ s,-s,-s], [ s, s, s], [ s, s,-s],
        # Abajo
        [-s,-s,-s], [ s,-s,-s], [ s,-s, s],
        [-s,-s,-s], [ s,-s, s], [-s,-s, s],
        # Arriba
        [-s, s,-s], [ s, s,-s], [ s, s, s],
        [-s, s,-s], [ s, s, s], [-s, s, s],
    ], dtype=np.float32)
    return vertices

class Scene:
    def __init__(self, ctx):
        self.ctx = ctx
        self.entities = []

    def setup_city(self):
        plane = Entity(self.ctx, create_plane(20), color=(0.4, 0.4, 0.4))
        cube1 = Entity(self.ctx, create_cube(2), color=(0.8, 0.2, 0.2))
        cube2 = Entity(self.ctx, create_cube(3), color=(0.2, 0.2, 0.8))

        # Transformaciones básicas
        cube1.model[3, :3] = [3, -1, -2]
        cube2.model[3, :3] = [-4, -1.5, 3]

        self.entities = [plane, cube1, cube2]

    def draw(self, view, projection):
        for e in self.entities:
            e.draw(view, projection)

    def add(self, obj):
        self.objects.append(obj)

    def update(self):
        for obj in self.entities:
            obj.update()


