from machine import ADC
from time import sleep_ms

sensor = ADC(4)                                     #Temperatursensor im Chip
def messen(anzahl):
    summe = 0
    
    for i in range(anzahl):							#10 mal Temperatur messen
        #folgendes aus Vorlesungsscript entnommen
        wert = sensor.read_u16()					#Sensor auslesen
        spannung = wert * 3.3 / 65535				
        grad = 27 - (spannung - 0.706) / 0.001721	#aus dem "wert" °C berechnen
        summe += grad								#berechnet die Summe aller messungen
        sleep_ms(10)
    
    mittelwert = summe /anzahl
    return round(mittelwert * 10)					#gibt den mittelwert als dreistellige zahl aus
