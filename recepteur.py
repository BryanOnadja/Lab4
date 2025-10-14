from machine import UART, Pin
import time

uart = UART(1, baudrate=9600, tx=Pin(8), rx=Pin(9))
uart.init(bits=8, parity=None, stop=1)

while True:
    if uart.any() >= 4:  # Vérifie qu'au moins 4 octets sont disponibles
        data = uart.read(4)
        if data is not None and len(data) == 4:
            print("Données reçues :", data)
        else:
            print("Erreur ou données incomplètes :", data)
    time.sleep(0.1)

