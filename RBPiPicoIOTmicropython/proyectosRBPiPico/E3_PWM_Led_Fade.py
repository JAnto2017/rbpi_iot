from machine import Pin, ADC,PWM
from time import sleep
led_pwm=PWM(Pin(5))
led_pwm.freq(500)

try:
  while True:
    for duty in range(0,65536,1024):
      led_pwm.duty_u16(duty)
      sleep(0.02)
      print("Subir ", duty)
    for duty in range(65535,0,-1024):
      led_pwm.duty_u16(duty)
      sleep(0.02)
      print("Bajando ",duty)
except KeyboardInterrupt:
  led_pwm.deinit()
  print("PWM STOPPPPPPPPP")