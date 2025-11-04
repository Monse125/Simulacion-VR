from core.app import App
from core.scene import Scene

if __name__ == "__main__":
    app = App()
    scene = Scene(app.ctx)
    scene.setup_city()
    app.run(scene)
