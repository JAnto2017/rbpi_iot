from machine import Pin, ADC
from time import sleep

pot = ADC(Pin(26))

while True:
  pot_value = pot.read_u16() # read value, 0-65535 across voltage range 0.0v - 3.3v
  pot_value=pot_value*400/65535
  print(pot_value," °C")
  sleep(0.1)