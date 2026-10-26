from ursina import *
from mainmenu.startmenu import *
from mainmenu.studio import *
#loading
bg = Panel(
    parent = camera.ui,
    scale = (4,4),
    alpha = 1,
    color = color.black,
    enabled=True)

loading = Animation(
    parent = bg,                                   # this is important for the animation to load in the 2D space
    name = 'mainmenu/textures/loading2.gif',
    loop = True,
    autoplay = True,
    frame_times = None,
    origin = (-3.65,1.8,2),
    #position = (.67, -.37),
    scale = .05,
    enabled = True,
    alpha = 0
)


def loading_scr():
    loading.animate('alpha', 1, duration = 1)
    bg.animate('alpha', 0, duration = 7)
    invoke(show_menu, delay = 5)




