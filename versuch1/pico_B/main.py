from machine import Pin, UART
from time import sleep_ms

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))       # UART initialisieren
data_received = False

def uart_handler(uart):         # interrupt handler, setzt flag auf True
    global data_received
    data_received = True

uart.irq(uart_handler, UART.IRQ_RXIDLE)     # Interrupt, Trigger: Empfangsleitung inaktiv

while True:
    if data_received:
        data_received = False

        while uart.any():
            message = uart.readline()

            if message:
                print(int(message))

    sleep_ms(10)