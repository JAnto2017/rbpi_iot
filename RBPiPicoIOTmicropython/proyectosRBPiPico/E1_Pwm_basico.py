from machine import Pin, ADC,PWM
from time import sleep

led_pwm_1=PWM(Pin(5))
led_pwm_1.freq(500)
led_pwm_1.duty_u16(32250)#50%
#0-->0%
#65535-->100%

while True:
  print("Hola PWM")
  sleep(1)    