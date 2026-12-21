from machine import Pin, UART, ADC                      # Module einbinden
from time import sleep, sleep_ms, ticks_ms
import uart_a, temp

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))     # UART initialisieren, verwendet default Pins

while True:
    start = ticks_ms()          # Zeitmesser, optional, nur zur Verifikation

    wert = temp.messen(10)      # Hauptaufgabe Pico A: messen dann senden
    uart_a.senden(uart, wert)   #
    #print(wert)
    sleep(0.8)                  # delay für ~ 1 Wert/sec

    print(f"Zeit:{ticks_ms() - start}")      # Zeitmesser, optional, nur zur Verifikation