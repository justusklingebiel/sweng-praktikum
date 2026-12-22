from machine import Pin, UART, ADC             # Module einbinden
from time import sleep_ms, ticks_ms, ticks_diff
import uart_a, temp

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))     # UART initialisieren, verwendet default Pins

start = ticks_ms()

while True:
    # Zeitmesser, optional, nur zur Verifikation

    if (ticks_diff(ticks_ms(), start)) >= 1000:
        start = ticks_ms()
        
        wert = temp.messen(10)      # Hauptaufgabe Pico A: messen dann senden
        uart_a.senden(uart, wert)   #

    sleep_ms(10)     # Zeitmesser, optional, nur zur Verifikation