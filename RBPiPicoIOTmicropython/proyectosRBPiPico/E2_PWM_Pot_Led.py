from machine import Pin, ADC,PWM
from time import sleep

led_pwm=PWM(Pin(5))
pot=ADC(Pin(26))

led_pwm.freq(500)

while True:
  pot_value=pot.read_u16()#
  led_pwm.duty_u16(pot_value)#
  sleep(0.02)
  if pot_value>50000:
    break
led_pwm.deinit()
print("PWM STOP ",pot_value)