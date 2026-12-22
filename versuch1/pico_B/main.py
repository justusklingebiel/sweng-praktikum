from machine import Pin, UART
from time import sleep_ms
from ausgabe import ausgabe, pins

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))       # UART initialisieren
pin_list = pins()

data_received = False
ziel = 240
temp = None

def uart_handler(uart):         # interrupt handler, setzt flag auf True
    global data_received
    data_received = True

uart.irq(uart_handler, UART.IRQ_RXIDLE)     # Interrupt, Trigger: Empfangsleitung inaktiv

while True:
    if data_received:           # wenn interrupt getriggert wurde
        data_received = False

        while uart.any():       # während zeichen im uart-Buffer sind 
            message = uart.readline()       # wird je eine zeile ausgelesen

            if message:
                temp = int(message)         # dann gespeichert
                ausgabe(pin_list, temp, ziel)       # und ausgegeben

    sleep_ms(10)