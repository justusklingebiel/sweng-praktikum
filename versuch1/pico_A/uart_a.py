from machine import Pin, UART
from time import sleep

def led_flash(led=Pin("LED", Pin.OUT), duration=0.1):
    led.on()
    sleep(duration)
    led.off()

def send(uart_id, message):
    uart_id.write(f"{message}\n")
    led_flash()