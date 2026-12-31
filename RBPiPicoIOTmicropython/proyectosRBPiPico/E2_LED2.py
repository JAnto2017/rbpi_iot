from machine import Pin
from utime import sleep

print("Hello, Pi Pico!")

numero5 = Pin(5, Pin.OUT)
numero9 = Pin(9, Pin.OUT)
while True:
  numero5.toggle()
  numero9.toggle()
  #led.value(1)
  #led1.value(0)
  sleep(2)
  #led.value(0)
  #led1.value(1)
  #sleep(1)
