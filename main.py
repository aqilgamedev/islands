import cProfile

from ursina import *
from ursina.shaders import unlit_shader
from ursina.ursinastuff import invoke

import threadpoint
#----CS PRG--PURNINSULS#

derectstart = False
#Text.default_font = "mainmenu/fonts/pixel.ttf"
from gc import enable
app = Ursina()
Entity.default_shader = unlit_shader

window.entity_counter.enabled = False
window.collider_counter.enabled = False
window.windowed = True
if derectstart:
    threadpoint.load()
else:
    from mainmenu.studio import *
    from mainmenu.loading import *
    from mainmenu.startmenu import *

    invoke(show_startup, delay = 2)

#cProfile.run('app.run()', 'game_stats.prof')
app.run()
#profiler console  pyinstrument -o profile.html main.py
#python -m nuitka --standalone --onefile --enable-plugin=tk-inter main.py