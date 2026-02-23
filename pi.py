import logging
import os
import psutil

from custommath import bytes_to_human_readable

def read_bus(file):
    f = open(file,"rt")
    value = int(f.readline())
    f.close
    return value

def temp_val():
    t = read_bus("/sys/class/thermal/thermal_zone0/temp")/1000
    logging.info(f"Internal temperature: {t}°C")
    return(t)

def mem_val():
    memory_usage = psutil.virtual_memory()
    logging.info(f"Memory usage: {memory_usage.percent}")
    return(memory_usage.percent)

def cpu_val():
    cpu_usage = psutil.cpu_percent()
    logging.info(f"CPU usage: {cpu_usage}")
    return(cpu_usage)

# assign folder path
Blockpath = '/media/archive/.bitcoin/blocks'
Chainpath = '/media/archive/.bitcoin/chainstate'


def size_val():
    global sizeblocks
    sizeblocks = 0
    for ele in os.scandir(Blockpath):
        sizeblocks+=os.path.getsize(ele)
    global sizechain
    sizechain = 0
    for ele in os.scandir(Chainpath):
        sizechain+=os.path.getsize(ele)
    logging.info(f"Blockchain size: {bytes_to_human_readable(sizeblocks)}")
    logging.info(f"Chainstate size: {bytes_to_human_readable(sizechain)}")
    size = str(bytes_to_human_readable(sizeblocks)) + "+" + str(bytes_to_human_readable(sizechain))
    return size