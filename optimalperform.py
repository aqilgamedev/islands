import pstats

import sys
import subprocess
subprocess.check_call([sys.executable, "-m", "pip", "install", "mysql-connector-python"])
import mysql.connector
print(mysql.connector.__version__)

#p = pstats.Stats('game_stats.prof')
#p.strip_dirs().sort_stats('tottime').print_stats(300)