from machine import Pin, UART
from time import sleep

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))
status_led = Pin("LED", Pin.OUT)

while True:
    uart.write("Hello World!\n")
    status_led.on()
    sleep(0.1)
    status_led.off()
    sleep(0.9)