from ursina import *

#app = Ursina(development_mode = False)




back = Texture('mainmenu/textures/bg1.png')

b = Entity(
    parent = camera.ui,
    scale = (camera.aspect_ratio, 1) if camera.aspect_ratio > 1 else (1, 1/camera.aspect_ratio),
    texture = back,
    model = 'quad',
    color = color.gray,
    z = 1,
    enabled = False
)



# MAIN MENU
menu = ['PURRNINSULA - TEST MENU','PLAY NEW WORLD', 'LOAD WORLD', 'QUIT']


btaudio = Audio(sound_file_name = 'mainmenu/audio/button_click.wav', autoplay = False)

title = Entity(
    parent  =  camera.ui,
    model = 'quad',
    texture = 'mainmenu/textures/title.png',
    scale = 1.3,
    origin = (0, 0),
    position = (0, 0.31),
    enabled = False
)


buttons = []
offset = 0.09
for menu_option in menu[1:]:
    button = Button(
        text = menu_option,
        text_scale = 3.7,
        scale = (0.6, 0.6),
        color = color.white,
        texture = 'mainmenu/textures/button_new.png',
        origin = (0, 0),
        position =  (0, offset),
        pressed_color = color.black,
        on_click = btaudio.play,
        enabled = False,
    )
    buttons.append(button)
    button.on_mouse_enter = lambda b=button: b.animate_scale((0.7,0.7), duration = 0.05)
    button.on_mouse_exit = lambda b=button: b.animate_scale((0.6,0.6), duration = 0.05)
    button.collider = BoxCollider(button, size = Vec3(0.5, 0.5, 0))
    button.text_entity.font = 'pixel.ttf'
    button.text_entity.size = 0.12
    offset-=0.2

#For a game-quit conformation choice
confirm_panel =  None
def quit():
    global confirm_panel
    if confirm_panel:
        return  # already open, don't stack duplicates

    confirm_panel = Entity(
        parent=camera.ui,
        model='quad',
        texture='mainmenu/textures/frame.png',
        origin=(0, 0),
        position=(0, 0),
        scale=(0.7, 0.5),
        z=-1
    )

    confirm_text = Text(
        parent=confirm_panel,
        text='Are you sure you\n\nwant to quit?',
        origin=(0, 0),
        position=(0, 0.15, -0.1),
        font = 'pixel.ttf',
        scale=(2, 2.5)
    )

    yes_button = Button(
        parent=confirm_panel,
        text='YES',
        text_scale = 3,
        texture = 'mainmenu/textures/small_button.png',
        scale=(0.45, 0.5),
        position=(-0.2, -0.15, -0.1),
        color = color.white,
        pressed_color = color.black
    )
    yes_button.text_entity.font = 'pixel.ttf'
    yes_button.on_click = Sequence(
        Func(btaudio.play),
        Wait(0.1),
        Func(application.quit)
    )

    no_button = Button(
        parent=confirm_panel,
        text='NO',
        text_scale = 3,
        texture = 'mainmenu/textures/small_button.png',
        scale=(0.45, 0.5),
        position=(0.2, -0.15, -0.1),
        color = color.white,
        pressed_color = color.black
    )
    no_button.text_entity.font = 'pixel.ttf'
    no_button.on_click = Sequence(
        Func(btaudio.play),
        Wait(0.1),
        Func(close_prompt)
    )

startgamen = False

def startgame():
    global startgamen
    for e in [b, title] + buttons + [settings, credits, info]:


        e.enabled = False
    #from mainmenu.loading import loading
    #import mainmenu.studio as mb
    #mb.bg.enable()
    #loading.enabled = True
    #mb.bg.enabled =False
    #loading.enabled = False



    if startgamen != True:
        import threadpoint
        threadpoint.NoiseThreading()
        startgamen = True


def loadingmenu():
    from mainmenu.loading import loading
    loading.enabled = True

def close_prompt():
    global confirm_panel
    destroy(confirm_panel)
    confirm_panel = None


buttons[-1].on_click = Sequence(
    Func(btaudio.play),
    Wait(0.1),
    Func(quit))

buttons[0].on_click = Sequence(
    Func(btaudio.play),
    Wait(0.1),
    Wait(.2),
    #Func(loadingmenu),
    #Wait(.1),
    Func(startgame))


def load():
    global startgamen
    for e in [b, title] + buttons + [settings, credits, info]:
        e.enabled = False

    if startgamen != True:
        import threadpoint
        threadpoint.load()
        startgamen = True

buttons[-2].on_click = Sequence(
    Func(load)
)
#For the mini-menus at the bottom

settings = Button(
    parent = camera.ui,
    origin = (0, 0), position = (0.8, -0.45),
    scale = (0.08, 0.08),
    texture = 'mainmenu/textures/settings.png',
    color = color.white,
    on_click = btaudio.play,
    enabled = False
)


credits = Button(
    parent = camera.ui,
    origin = (0, 0), position = (0.7, -0.45),
    scale = (0.08, 0.08),
    texture = 'mainmenu/textures/credits.png',
    color = color.white,
    on_click = btaudio.play,
    enabled = False
)

info = Button(
    parent = camera.ui,
    origin = (0, 0), position = (-0.8, -0.45),
    scale = (0.08, 0.08),
    texture = 'mainmenu/textures/info.png',
    color = color.white,
    on_click = btaudio.play,
    enabled = False
)



def show_menu():
    from mainmenu.studio import bg, logo
    from mainmenu.loading import loading
    bg.enabled = False; logo.enabled = False; loading.enabled = False
    for e in [b,title] + buttons + [settings, credits, info]:
        e.enabled = True
        e.alpha = 0
        e.animate('alpha', 1, duration = 1.2)
        if isinstance(e, Button) and e.text_entity:        #checks whether 'e' is a button object
            e.text_entity.alpha = 0
            e.text_entity.animate('alpha', 1, duration = 1.5)


