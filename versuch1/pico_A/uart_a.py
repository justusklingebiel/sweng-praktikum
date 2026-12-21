from machine import Pin, UART
from time import sleep

def led_flash(led=Pin("LED", Pin.OUT), duration=0.1):       # lässt die eingebaute led einmal blinken, optisches Feedback für versendete Nachricht
    led.on()
    sleep(duration)
    led.off()

def senden(uart_id, message):   # ist quasi uart.write mit led Feedback
    uart_id.write(message)      # bin noch unschlüssig wegen der uart id, ist eig. umsonst da eh nur ein uart port verwendet wird
    led_flash()