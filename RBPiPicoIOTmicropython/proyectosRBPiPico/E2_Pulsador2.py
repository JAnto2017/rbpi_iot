from machine import Pin
from time import sleep

# Configura el botón 1 con pull-up
button1 = Pin(0, Pin.IN, Pin.PULL_UP)

# Configura el botón 2 con pull-down
button2 = Pin(6, Pin.IN, Pin.PULL_DOWN)

while True:
  if button1.value()==0:
    print("boton gpio 0")
    print("boton gpio 0")
  if button2.value()==1:
    print("boton gpio 6")
    # Imprime el estado del botón 1 (pin 0)
    #print("Estado de button1 (Pin 0):", button1.value())  # 0 si está presionado, 1 si no
    # Imprime el estado del botón 2 (pin 6)
    #print("Estado de button2 (Pin 6):", button2.value())  # 0 si está presionado, 1 si no
  print("------------------------------------")
  sleep(0.5)
  