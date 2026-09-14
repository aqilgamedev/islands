from ursina import *
import threadpoint
#----CS PRG--PURNINSULS#

derectstart = False

from gc import enable
app = Ursina()
window.windowed = True
if derectstart:
    threadpoint.load()
else:
    from mainmenu.studio import *
    from mainmenu.loading import *
    from mainmenu.startmenu import *

    invoke(show_startup, delay = 2)


app.run()
#python -m nuitka --standalone --onefile --enable-plugin=tk-inter main.py