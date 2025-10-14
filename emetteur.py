from machine import UART, Pin
import time

uart = UART(1, baudrate=9600, tx=Pin(8), rx=Pin(9))
uart.init(bits=8, parity=None, stop=1)

while True:
    uart.write(b"ABCD")  # Envoie 4 octets
    print("Message envoyé : ABCD")
    time.sleep(1)        # Envoie toutes les secondes
