#! python3 - 1
'''
This software is free (as in freedom). The main code is reased under the GNU General Public License.
The ssd1306 module  is released under the MIT License (https://github.com/micropython/micropython-lib/
blob/master/micropython/drivers/display/ssd1306/ssd1306.pyand the tiny QR reader by usefulsensors
is released under the Apache License V2.

This package reads human readable short QR codes and translates these to vpin numbers which are sent
over serial to the DCC-EX command station (of course you are free to repurpose this fo any other use.)
'''
_RPL = False

import sys
from micropython import const
from machine import Pin, I2C, SoftI2C
from time import sleep
from QR_Read_Class import QR_Read
from ssd1306 import SSD1306_I2C as display1306
from easy_comms import Easy_comms
from QR_Lookup_table import qr_lookup_table as vpins

data_buf = []
addr = 0x00
TINY_CODE_READER_DELAY = 0.4
com1 = Easy_comms(uart_id=1, baud_rate=115200)
com1.start()
# i2c is used for the QR Reader and may be used by a 1306 oled display if attached
i2c = SoftI2C( sda=6, scl=7 )
#Initialize display if connected
try:
    oled = display1306(128, 64, i2c)
except:
    oled = False
    if _RPL: print("No display found")
if oled:
    if _RPL: print("oled ready")
    oled.fill(1)
    sleep(0.5)
    oled.fill(0)
    
# setup QR reader
QR = QR_Read(i2c)

while True:
    sleep(TINY_CODE_READER_DELAY)
    # Check if we have a QR code
    message = QR.Read_code()
    if not message == None:
        if _RPL: print(message)
        vpin = vpins.get(message) # returns vpin number. Maybe zero (0) or within range of vpin numbers
        if vpin:
            #create command and send to CS
            com1.send(f"<z {vpin}>")
            sleep(5)
            com1.send(f"<z -{vpin}>")
            sleep(0.01)
            # reset pin
            vpin=0
        #vpin number 0 is ignored even when the QR code was valid.
        

           



