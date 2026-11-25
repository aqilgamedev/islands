from ursina import *



class PauseMenu(Entity):
    def __init__(self):
        super().__init__(parent=camera.ui)
        self.m = Entity(parent=self,ignore_paused=True)
        btaudio = Audio(sound_file_name = 'mainmenu/audio/button_click.wav', autoplay = False)
        self.bg = Entity(
            parent=self.m,
            model='quad',
            alpha=0.5,
            color=color.black,
            scale=(2, 1),
            ignore_paused=True
        )
        pause = Text(
            parent = self.m,
            text='Pause Menu',
            origin=(0, 0),
            position=(0, 0.25, -0.1),
            font = 'pixel.ttf',
            scale=(1.2, 1.2),
            ignore_paused=True
        )
        

        
        
        
        play = Button(
            parent = self.m,
            texture = 'mainmenu/textures/play.png',
            scale = (0.1, 0.1),
            color = color.white,
            on_click = btaudio.play,
            pressed_color = color.black,
            origin = (0, 0), position = Vec3(-0.06425926, 0.09259259, 0),
            ignore_paused = True
        )




        play.on_click = Sequence(
            Func(application.resume),
            Func(self.disablemenu),
            Wait(.1),
            Func(btaudio.play),
            ignore_paused=True

        )

        
        set = Button(
            parent = self.m,
            texture = 'mainmenu/textures/settings.png',
            scale = (0.1, 0.1),
            color = color.white,
            on_click = btaudio.play,
            pressed_color = color.black,
            origin = (0, 0), position = Vec3(0.05, 0.09166667, 0),
            ignore_paused=True
        )

        exit = Button(
            parent=self.m,
            texture='textures/exit.png',
            scale=(0.1, 0.1),
            color=color.white,
            pressed_color=color.black,
            origin=(0, 0), position=Vec3(-0.06425926, -0.023518517, 0)  # (-0.006333334, -0.023518517, 0)
        )


        save = Button(
            parent=self.m,
            texture='textures/save.png',
            scale=(0.1, 0.1),
            color=color.white,
            pressed_color=color.black,
            origin=(0, 0), position=Vec3(0.05, -0.023518517, 0)  # (-0.006333334, -0.023518517, 0)
        )
        
        exit.on_click = Sequence(
            Func(btaudio.play),
            Wait(0.3),
            Func(self.saveandexit),
            Wait(.5),
            Func(application.quit),
            ignore_paused=True

        )

        save.on_click = Sequence(
            Func(btaudio.play),
            Wait(0.3),
            Func(self.save),
            #Wait(.5),
            #Func(application.quit),
            ignore_paused=True
        )

    def saveandexit(self):
        import threadpoint
        threadpoint.save()

    def save(self):
        import threadpoint
        threadpoint.save()

    def enablem(self):
        self.m.enabled = True
        application.paused = True

    def disablemenu(self):
        application.paused = False
        self.m.enabled = False




