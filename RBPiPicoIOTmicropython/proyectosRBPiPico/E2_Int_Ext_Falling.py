from machine import Pin
# Configurar el pin para la interrupción (por ejemplo, GPIO 14)
button = Pin(14, Pin.IN, Pin.PULL_UP)  # Botón con resistencia pull-up
# Función que se llamará cuando ocurra la interrupción
global i
i=0
def handle_falling_edge(pin):
    global i
    i=i+1
    print("Flanco de bajada detectado.",i)
# Configurar la interrupción para flanco de bajada
button.irq(trigger=Pin.IRQ_FALLING, handler=handle_falling_edge)
# Bucle principal
print("hola")

while True:
    pass  # Mantener el programa en ejecución