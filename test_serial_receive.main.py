#! python3 - 1
'''
Test file to see the QR code from a serial receiving MCU. Displays results on an oled display and prints to REPL
'''
_RPL = True 

import sys
from micropython import const
from machine import Pin, I2C, SoftI2C
from time import sleep
from ssd1306 import SSD1306_I2C as display1306
from easy_comms import Easy_comms
from QR_Lookup_table import qr_lookup_table as vpins
# swap dictionary values and keys
vpins_alt = {y: x for x, y in vpins.items()}
if _RPL: print(vpins_alt.get(300))

data_buf = []
addr = 0x00
# i2c is used for the QR Reader and may be used by a 1306 oled display if attached
i2c = SoftI2C( sda=6, scl=7 )
#Initialize display if connected
# print(i2c.scan())
com1 = Easy_comms(uart_id=1, baud_rate=115200)
com1.start()

try:
    oled = display1306(128, 64, i2c)
except:
    oled = False
    if _RPL: print("No display found")
if oled:
    if _RPL: print("oled ready")
    oled.fill(1)
    oled.show()
    sleep(0.75)
    oled.fill(0)
    oled.show()
    oled.text("Good Morning",0,0,1) 


while True:
    message = com1.read()
#    message = "301"

    if message:
        print(f"message received: {message.strip('\n')}")
        if not message == None:
            msg=int(message.strip('\n'))
            message = vpins_alt.get(msg)
            if _RPL: print(f"{msg} - {message}")
            oled.fill(0)
            oled.show()
            oled.text(f"{msg} - {message}",0,0,1)
    sleep(0.2)
    #vpin number 0 is ignored even when the QR code was valid.


           



