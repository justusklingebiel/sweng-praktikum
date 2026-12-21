from machine import Pin, UART, ADC
from time import sleep, sleep_ms, ticks_ms
import uart_a, temp

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))

while True:
    start = ticks_ms()
    wert = temp.messen(10)
    uart_a.senden(uart, wert)
    print(wert)
    sleep(0.8)
    print(f"Zeit:{ticks_ms() - start}")