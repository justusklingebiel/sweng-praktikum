from machine import Pin, UART
from time import sleep

def led_flash(led=Pin("LED", Pin.OUT), duration=0.1):
    led.on()
    sleep(duration)
    led.off()

def senden(uart_id, message):
    uart_id.write(f"{message}")
    led_flash()