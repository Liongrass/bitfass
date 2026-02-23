# Modules
import asyncio
import logging
import schedule
from time import sleep

# Functions and variables
from bitcoin import getlastblock
from display import initialize, shutdown #, epd
from screens import make_idlescreen
#from waveshare_epd import epd3in7

####### MAIN ########

# The main function is run, showing the idle screen and waiting for button to be pressed

async def main():
	logging.info("Starting Bitfaß")
	while True:
		try:
			await getlastblock()
			#await getbitcoininfo()
			#logging.info("Waiting 3s")
			sleep(3)
		except KeyboardInterrupt:
			shutdown()
			#exit()

asyncio.run(main())