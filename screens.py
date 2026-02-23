# Modules
import logging
import os
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

# Functions and variables
from display import display_screen, epd
from custommath import bytes_to_human_readable, millify
from pi import temp_val, cpu_val, mem_val, size_val
from var import fontsize_a, fontsize_b, picdir, fontA, fontAs, fontB
from waveshare_epd import epd3in52b

canvas_width = epd3in52b.EPD_WIDTH
canvas_height = epd3in52b.EPD_HEIGHT

indent = 3
h = fontsize_a + 2

def make_idlescreen():
    screen_img_b = Image.open(os.path.join(picdir, '21UP_b.bmp'))
    screen_img_r = Image.open(os.path.join(picdir, '21UP_r.bmp'))
    display_screen(screen_img_b, screen_img_r)

def make_infoscreen(block, blockstats, network, mempool):
    screen_img_b = Image.new('1', (epd.width, epd.height), 255)
    screen_img_r = Image.new('1', (epd.width, epd.height), 255)

    print(datetime.fromtimestamp(block['time']).strftime('%H:%M:%S'))

    drawblack = ImageDraw.Draw(screen_img_b)
    drawred = ImageDraw.Draw(screen_img_r)
    #drawred.text((x, y)
    drawblack.text((epd.width - indent, indent), str(block['hash']), font = fontAs, fill = 0, anchor="rt")
    drawblack.text((indent, 9), "Block " + str(block['height']) + " found at " + datetime.fromtimestamp(block['time']).strftime('%H:%M:%S'), font = fontA, fill = 0)
    drawblack.text((indent, 9 + 1*h), str(round(blockstats['total_weight']/40000, 2)) + "% full." + "containing " + str(block['nTx']) + " txns", font = fontA, fill = 0)
    drawblack.text((indent, 9 + 2*h), "paying >"  + str(blockstats['minfeerate']) + " sat/vB, " + str(millify(blockstats['totalfee'])) + " sats total,", font = fontA, fill = 0)
    drawblack.text((indent, 9 + 3*h), "transfering  " + str(round(blockstats['total_out']/100000000, 2)) + " BTC.", font = fontA, fill = 0)
    if blockstats['utxo_increase_actual'] < 0:
        drawblack.text((indent, 9 + 4*h), str(blockstats['utxo_increase_actual'] * -1) + " UTXOs were destroyed (net).", font = fontA, fill = 0)
    else:
        drawblack.text((indent, 9 + 4*h), str(blockstats['utxo_increase_actual']) + " UTXOs were created (net).", font = fontA, fill = 0)

    bitcoin = Image.open(os.path.join(picdir, 'bitcoin.bmp'))
    for i in range(13):
        screen_img_r.paste(bitcoin, (5 + i*18, 6*h + 7))

    drawblack.text((indent, 9 + 8*h), "There are " + str(mempool['size']) + " txns (" + str(bytes_to_human_readable(mempool['bytes'])) + ")", font = fontA, fill = 0)
    drawblack.text((indent, 9 + 9*h), "with " + str(millify(mempool['total_fee']*100000000)) + " SAT in fees outstanding.", font = fontA, fill = 0)
    drawblack.text((indent, 9 + 10*h), "Incoming connections: " + str(network['connections_in']), font = fontA, fill = 0)
    drawblack.text((indent, 9 + 11*h), network['localaddresses'][0]['address'], font = fontAs, fill = 0)
    drawblack.text((indent, 12*h), "Blockchain: " + size_val(), font = fontA, fill = 0)

    for i in range(13):
        screen_img_r.paste(bitcoin, (5 + i*18, 14*h - 2))

    drawblack.text((indent, 16*h), "Internal temperature: " + str(temp_val()) + "°C", font = fontA, fill = 0)
    drawblack.text((indent, 17*h), "Memory: " + str(mem_val()) + "%" + ", CPU: " + str(cpu_val()) + "%", font = fontA, fill = 0)
    
    drawblack.text((epd.width/2, epd.height), "BITCOIN LIVES ANOTHER DAY", font = fontB, fill = 0, anchor="ms")
    screen_img_b = screen_img_b.rotate(180)
    screen_img_r = screen_img_r.rotate(180)
    display_screen(screen_img_b, screen_img_r)