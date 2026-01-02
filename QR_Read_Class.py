#! python3 - 1
'''
tiny QR reader by usefulsensors
'''
import struct
from time import sleep
import machine
_RPL = False
class QR_Read:
    # The code reader has the i2c ID of hex 0c, or decimal 12 this is immutable
    TINY_CODE_READER_I2C_ADDRESS = 0x0C
    # How long to pause between sensor polls.
    TINY_CODE_READER_LENGTH_OFFSET = 0
    TINY_CODE_READER_LENGTH_FORMAT = "H"
    TINY_CODE_READER_MESSAGE_OFFSET = TINY_CODE_READER_LENGTH_OFFSET + struct.calcsize(TINY_CODE_READER_LENGTH_FORMAT)
    TINY_CODE_READER_MESSAGE_SIZE = 254
    TINY_CODE_READER_MESSAGE_FORMAT = "B" * TINY_CODE_READER_MESSAGE_SIZE
    TINY_CODE_READER_I2C_FORMAT = TINY_CODE_READER_LENGTH_FORMAT + TINY_CODE_READER_MESSAGE_FORMAT
    TINY_CODE_READER_I2C_BYTE_COUNT = struct.calcsize(TINY_CODE_READER_I2C_FORMAT)

    def  __init__(self, i2c):
        self.i2c = i2c

# Uncomment this to see what peripherals were detected on the bus. We would
# expect to see [12] as the output, since that's the sensor's ID.
# print(i2c.scan())

# Keep looping and reading the sensor results until we get a QR
# code that lets us connect.
    def Read_code(self):
            read_data = self.i2c.readfrom(self.TINY_CODE_READER_I2C_ADDRESS,self.TINY_CODE_READER_I2C_BYTE_COUNT)
            message_length,  = struct.unpack_from(self.TINY_CODE_READER_LENGTH_FORMAT, read_data, self.TINY_CODE_READER_LENGTH_OFFSET)
            message_bytes = struct.unpack_from(self.TINY_CODE_READER_MESSAGE_FORMAT, read_data, self.TINY_CODE_READER_MESSAGE_OFFSET)
            print(f"{message_length}",end=' ')
            if message_length > 0:
                try:
                    message_string = bytearray(message_bytes[0:message_length]).decode("utf-8")
                    if message_string != 0:
                        # when code is found
                        if _RPL: print (f"QR code read: {message_string}")
                        return ( message_string)
                    else:
                        if _RPL: print(f"Couldn't interpret {message_string} as a valid code" )
                        return None
                except:
                    if _RPL: print("Couldn't decode as UTF 8")
                    return None
            else:
                if _RPL: print("-", end=' ')
                return None
