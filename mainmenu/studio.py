from ursina import *
from mainmenu.loading import *

# STUDIO CARD

bg = Panel(
    parent = camera.ui,
    scale = (4,4),
    alpha = 1,
    color = color.black,
    enabled=True)



logo = Animation(
    parent = bg,
    name = 'mainmenu/textures/studio.gif',
    scale = (0.2, 0.2),
    origin = (0, 0,1),
    position = (0, 0),
    autoplay = True,
    loop = False,
    enabled = True,
    alpha = 0,
    frame_times = None
)

def show_startup():
    logo.animate('alpha', 1, duration = 3.2)
    logo.start()
    invoke(hide_studio, delay = 7.8)                      # invoke() - used to call another func until a delay of time

def hide_studio():
    logo.animate('alpha', 0, duration = 1.4)
    bg.enabled = False
    invoke(loading_scr, delay = 2)

