# Modules
import logging
import os
import sys

# Functions and variables
from var import show_display
from waveshare_epd import epd3in52b

epd = epd3in52b.EPD()

def check_display():
	if show_display == True:
		logging.info("Display is enabled.")
		logging.debug("epd3in7")
	else:
		logging.info("Display is disabled.")

def initialize():
	if show_display == True:
		try:
			logging.info("Starting display init")
			epd.init()
		except IOError as e:
			logging.error(e)

def display_screen(screen_img_b, screen_img_r):
	if show_display == True:
		initialize()
		epd.display(epd.getbuffer(screen_img_b), epd.getbuffer(screen_img_r))
		epd.sleep()

def shutdown():
	if show_display == True:
		logging.info("Shutting down screen")
		epd.init()
		epd.Clear()
		epd3in52b.epdconfig.module_exit(cleanup=True)
	exit()