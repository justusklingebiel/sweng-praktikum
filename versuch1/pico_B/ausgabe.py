from machine import Pin
from time import sleep_ms

def pins(r='GP13', g='GP14', b='GP15'): # 
    pin_list = [Pin(r, Pin.OUT), Pin(g, Pin.OUT), Pin(b, Pin.OUT) ]
    return pin_list

def led_flash(led=Pin("LED", Pin.OUT), duration=100):       # lässt die eingebaute led einmal blinken, optisches Feedback für versendete Nachricht
    led.on()
    sleep_ms(duration)
    led.off()
    sleep_ms(duration)


def ausgabe(pins: list, T, zieltemperatur):
    
    print(T)													#gibt die Temperatur im Shell aus
    if T > (zieltemperatur - 10) and T < (zieltemperatur + 10):	#schaltet die grüne LED bei Zieltemperatur an
        pins[0].off()
        pins[1].on()
        pins[2].off()
        
    elif T <= (zieltemperatur - 10):							#schaltet die blaue LED bei zu kalter Temperatur an
        pins[0].off()
        pins[1].off()
        pins[2].on()
        
    else:														#schaltet die rote LED bei zu warmer Temperatur an
        pins[0].on()
        pins[1].off()
        pins[2].off()
        
     