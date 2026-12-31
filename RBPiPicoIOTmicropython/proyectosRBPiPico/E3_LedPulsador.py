from machine import Pin
from time import sleep
# Configura el botón 1 con pull-up
led20 = Pin(20, Pin.OUT)
# Configura el botón 2 con pull-down
button21 = Pin(21, Pin.IN, Pin.PULL_DOWN)

while True:
  if button21.value()==1:
    led20.value(1)
  else :
    led20.value(0)
  sleep(0.5)
  print("Estado es: ",button21.value())
    