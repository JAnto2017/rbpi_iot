from machine import Pin
from time import sleep

button = Pin(0, Pin.IN)

while True:
  print(button.value())
  if button.value()==1:
    print("Boton Presionado")
    
  sleep(0.1)