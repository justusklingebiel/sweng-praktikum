from machine import Pin, UART
from time import sleep, ticks_ms

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))       # UART initialisieren

# kleine setup sequenz
status_led = Pin("LED", Pin.OUT)

status_led.on()
sleep(0.1)
status_led.off()
sleep(0.1)
status_led.on()
sleep(0.1)
status_led.off()
sleep(0.1)


while True:
    if uart.any(): 

        start = ticks_ms() # Zeitmessung

        zeile = uart.readline()
        if zeile is not None:
            zeile = zeile.decode() # pyright: ignore[reportAttributeAccessIssue] # kommentar: Unterdrückung einer Fehlermeldung in VS Code, keine Relevanz
            print(zeile)    # Ausgabe in der Shell
            sleep(1)        # delay

            print(f"Zeit:{ticks_ms() - start}") # Zeitmessung