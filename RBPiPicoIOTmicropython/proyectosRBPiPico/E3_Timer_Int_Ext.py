from machine import Pin, Timer
from time import sleep

# Configurar el pin para la interrupción (por ejemplo, GPIO 14)
button = Pin(14, Pin.IN, Pin.PULL_DOWN)  # Botón con resistencia pull-down
# Configurar el pin del LED
led1 = Pin(5, Pin.OUT)
led2 = Pin(6, Pin.OUT)
led3 = Pin(7, Pin.OUT)
# En el ESP8266, puedes usar -1 para crear un temporizador de software
timer1 = Timer(-1)
timer2 = Timer(-1)
timer3 = Timer(-1)

global numero
numero=0

# Función que se llamará cuando ocurra la interrupción
def flanco_subida(pin):
    global numero
    numero=numero+1
    print("Flanco de subida detectado.",numero)
# Definir la función de callback para alternar el estado del LED
def prende_led1(timer):
    led1.value(not led1.value())
    #print("led1 on")
    #led el sensor DHT22
def prende_led2(timer):
    led2.value(not led2.value())
    #print("led2 on")
    #leer el sensor BTH750
def led_yellow(timer):
    #led3.value(not led3.value())
    led3.toggle()
    #print("led3 on")
    #Escribir en tft
# Configurar el temporizador para alternar el LED cada 500ms
timer1.init(period=3000, mode=Timer.PERIODIC, callback=prende_led1)
timer2.init(period=2000, mode=Timer.PERIODIC, callback=prende_led2)
timer3.init(period=1000, mode=Timer.PERIODIC, callback=led_yellow)
# Configurar la interrupción para flanco de subida
button.irq(trigger=Pin.IRQ_RISING, handler=flanco_subida)

while True:
  print("Hola todos",numero)
  sleep(1)

