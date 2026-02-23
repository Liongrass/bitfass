# Modules
from dotenv import load_dotenv
#import json
import logging
import os
import sys
#import time
#import traceback
from PIL import ImageFont

##### VARIABLES #####

load_dotenv()

##### BITCOIND RPC #####

rpc_host = os.getenv("RPC_HOST", "http://localhost:8332")
rpc_user = os.getenv("RPC_USER")
rpc_passwd = os.getenv("RPC_PASSWD")

##### SYSTEM #####

debuglevel = os.getenv("DEBUG_LEVEL", "INFO")

file_handler = logging.FileHandler('bitfass.log')
stdout_handler = logging.StreamHandler(sys.stdout)
handlers = [file_handler, stdout_handler]

logging.basicConfig(handlers=handlers, format='%(asctime)s %(levelname)s - %(message)s', level=debuglevel)
logging.info(f"Setting debug level at {debuglevel}")

production = os.getenv("PRODUCTION", "True").lower() in ('true', '1', 't')

##### DISPLAY #####

show_display = os.getenv("SHOWDISPLAY", "True").lower() in ('true', '1', 't')

picdir = os.path.join(os.path.dirname(os.path.realpath(__file__)), 'pic')
libdir = os.path.join(os.path.dirname(os.path.realpath(__file__)), 'lib')
if os.path.exists(libdir):
    sys.path.append(libdir)

font_a = os.getenv("FONTA", "Font.ttc")
font_b = os.getenv("FONTB", "Rushfordclean.otf")
fontsize_a = int(os.getenv("FONTSIZEA", 16))
fontsize_as = int(os.getenv("FONTSIZEA", 8))
fontsize_b = int(os.getenv("FONTSIZEB", 24))

#font36 = ImageFont.truetype(os.path.join(picdir, 'Font.ttc'), 36)
fontA = ImageFont.truetype(os.path.join(picdir, font_a), fontsize_a)
fontB = ImageFont.truetype(os.path.join(picdir, font_b), fontsize_b)
fontAs = ImageFont.truetype(os.path.join(picdir, font_a), fontsize_as)