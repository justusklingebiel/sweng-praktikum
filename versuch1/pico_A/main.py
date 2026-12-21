from machine import Pin, UART, ADC
from time import sleep, sleep_ms
import uart_a, temp

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))

while True:
    wert = temp.messen(10)
    uart_a.send(uart, wert)
    print(wert)
    sleep(0.9)