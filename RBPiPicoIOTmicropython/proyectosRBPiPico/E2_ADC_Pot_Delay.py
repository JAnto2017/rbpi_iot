from machine import Pin, ADC
from time import sleep

pot = ADC(Pin(26))
led=Pin(5,Pin.OUT)
while True:
  pot_value = pot.read_u16() # read value, 0-65535 across voltage range 0.0v - 3.3v
  #pot_value=pot_value*400/65535
  #print(pot_value," °C")
  #print(pot_value)
  led.value(1)
  sleep(pot_value*0.000006)#mseg
  led.value(0)
  sleep(pot_value*0.000006)
  print(pot_value*0.000006)
  