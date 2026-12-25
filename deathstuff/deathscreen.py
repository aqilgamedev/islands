from ursina import *

pauseall = False




class Deaths(Entity):
    def __init__(self,player):
        super().__init__()
        self.player = player
        self.tre = Entity(parent=camera.ui)
        self.e = Entity(
            parent = self.tre,
            model = 'quad',
            color = color.black,
            scale = (2, 2),
            z = 1.5,
            alpha = 0.8
        )

        btaudio = Audio(sound_file_name = 'audio/button_click.wav', autoplay = False)

        gameover = Entity(
            parent =self.tre,
            model = 'quad',
            color = color.white,
            texture = 'textures/gameover.png',
            origin = (0, 0),
            position = (0, 0.3),
            scale = (0.7, 0.2),
            z=-1
        )

        save = Button(
            parent = self.tre,
            model = 'quad',
            texture = 'textures/save.png',
            origin = (0, 0),
            position = (-0.1, -0.2),
            scale = (0.1, 0.1),
            color = color.white,
            on_click = self.loadsave,
            z=-1

        )

        exit = Button(
            parent = self.tre,
            model = 'quad',
            texture = 'textures/exit.png',
            origin = (0, 0),
            position = (0.1, -0.2),
            scale = (0.1, 0.1),
            color = color.white,
            z=-1
        )
        exit.on_click = Sequence(
            Func(btaudio.play),
            Wait(0.2),
                Func(application.quit)
        )

        save.on_click = Sequence(
            Func(btaudio.play),
            Wait(5),
            Func(self.loadsave)
        )

        self.tre.disable()



    def loadsave(self):

        #deleate all prev assets made

        for en in scene.entities:
            if hasattr(en,"layer"):
                if en.layer == "enemy":
                    en.health = 0

        application.pause()

                #print("yall don't deleat this ")

        application.resume()
        self.player.restore()
        #application.pause()
        """
        import loadworld
        import threadpoint
        threadpoint.World = loadworld.LoadWorld(threadpoint.gmain)
        """

