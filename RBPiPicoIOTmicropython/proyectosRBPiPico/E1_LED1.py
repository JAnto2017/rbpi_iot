from machine import Pin
from utime import sleep

print("Hello, Pi Pico!")

led = Pin(6, Pin.OUT)
while True:
  #print("Hello, Pi Pico!")
  #led.toggle()
  led.value(1)
  sleep(1)
  led.value(0)
  sleep(1)
