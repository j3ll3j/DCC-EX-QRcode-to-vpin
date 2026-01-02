# DCC-EX QR code to vpin

The aim of this project is to automate the sorting of freight wagons and uncouple each wagon, throw or reset the correct points to the right spot on a gravity fed yard. I use small QR codes with the wagon classification mounted underneath the the wagons. Through software a corresponding vpin number is forwarded to the DCC-EX command station over serial. Using EXRAIL we can now set actions to roll the wagons one by one to their spots in the yard.

## The hardware:

The hardware consist of the '*tiny QR reader*' board from *Useful Sensors*, a thumbnail sized PCB + camera which decodes any QR code and can be read via I2C (Qwiic connector). A Raspberry Pi Pico 2350 is used to translate the code to a vpin number and sends this via a serial connection the the Command Station. Optionally a 1306 oled display can be added to display the decoded QR codes and vpin numbers.

## The Software
The code is written in MicroPython because that's what I know. I would like to know C/C++ but I don't, so there. Feel free to transcribe it and let me know I'm willing to learn. 

The QR reader reads a code (or nothing) every 200ms. The reader itself is not programmable. The pico fetches any QR code via I2C and if valid will then lookup the code in the dictionary in QR_Lookup_table.py. This dictionary contains a list of wagon (sub)categories and the vpin numbers. It currently lists about 30+ categories and vpin numers starting at 300. *This is of course completely arbitrary and to apply the system to another use you only need to change QR_Lookup_table.py and adapt the EXRAIL scripts*
Next the vpin is send via serial connection to the command station as **<z** vpin**>** and **<z** -vpin**>** commands

## Progress
Details are still being worked out. The manufacturer states an ideal distance of 10-15 cm to read codes but I have been able to get as close as 5cm through a tiny 12 x 12 mm window in the rails in initial testing on a carboard test rig.  

I have a version that uses serial to communicate with the CS which does not need a HAL driver. This is more complicated as a solution for the CSB1, I'm told. I'll be working on a I2C version which will require a HAL driver

## License

My code is released under the GNU General Public License.

The ssd1306 module  is released under the MIT License 
(https://github.com/micropython/micropython-lib/blob/master/micropython/drivers/display/ssd1306/ssd1306.py

and the tiny QR reader by Useful Sensors is released under the Apache License V2.

