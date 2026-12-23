# RBPi Pico en IOT usando MicroPython

- [RBPi Pico en IOT usando MicroPython](#rbpi-pico-en-iot-usando-micropython)
  - [Introducción a la Programación en MicroPython](#introducción-a-la-programación-en-micropython)
    - [¿Qué es MicroPython?](#qué-es-micropython)
      - [Operadores Matemáticos](#operadores-matemáticos)
      - [Operadores Relacionales](#operadores-relacionales)
      - [Tipos de Datos](#tipos-de-datos)
      - [Condicionales](#condicionales)
      - [While y For](#while-y-for)
      - [Funciones Definidas por el Usuario](#funciones-definidas-por-el-usuario)
      - [Clases y Objetos](#clases-y-objetos)
      - [Módulos](#módulos)
    - [Ejemplo de Código en MicroPython](#ejemplo-de-código-en-micropython)
    - [Read-Evaluate-Print Loop](#read-evaluate-print-loop)
    - [Dispositivos que Soportan MicroPython](#dispositivos-que-soportan-micropython)
    - [Editor Thonny IDE](#editor-thonny-ide)
  - [Control de Sensores y Actuadores](#control-de-sensores-y-actuadores)
  - [Conectividad y Proyectos IoT](#conectividad-y-proyectos-iot)
  - [Desarrollo de un Proyecto IoT completo](#desarrollo-de-un-proyecto-iot-completo)

- - -

## Introducción a la Programación en MicroPython

La programación de la RBPi-Pico se usa MicroPython una versión ligera y fácil de utilizar.

### ¿Qué es MicroPython?

Es una implementación de Python 3 dirigida a uControladores y sistemas embebidos.

La gran diferencia entre Python y MicroPython, es que **MicroPython** fue diseñada para funcionar en condiciones limitadas, por lo que, no incluye todas las bibliotecas estándar; incluyendo un número limitado de subconjuntos de librerías Python. Si que incluye módulos para acceder al hardware de bajo nivel, existiendo bibliotecas para acceder a GPIO.

Los dispositivos con capacidades WiFi como el ESP8266, ESP32 y RBPi-Pico W incluyen módulos para soportar conexiones de red.

#### Operadores Matemáticos

- `+` : adición.
- `-` : substración.
- `*` : multiplicación.
- `/` : división con decimales.
- `//` :  división con número entero.
- `%` : resto de la división.

#### Operadores Relacionales

- `==` : igual.
- `!=` : distinto.
- `>`  : mayor que.
- `>`  : menor que.
- `>=` : mayor igual a.
- `<=` : menor igual a.

#### Tipos de Datos

- Integer : `a = 6`.
- Float   : `b = 95.32`.
- String  : `c = 'Hello World'`. _Se pueden utilizar comillas simples o dobles_.
- Boolean : `d = True`.

#### Condicionales

>[!NOTE]
> La identación estándar de Python es de 4 espacios.
> En MicroPython es de 2 espacios.

```python
if expr1:
  <statement1>
elif expr2:
  <statement2>
(...)
else:
  <statement>
```

#### While y For

```python
# Ejemplo con while
number = 1
while number <= 10:
  print(number)
  number = number + 1
```

```python
number = 1
for number in range(1, 11):
  print(number)
```

#### Funciones Definidas por el Usuario

```python
def mi_funcion(<arg1>, <arg2>, ...):
  <statement>
  (...)
  return variable
```

#### Clases y Objetos

La OOP tiene **clases** y se pueden crear **objetos** de esas clases.

```python
class Persona:
  name = ""
  age = 0
  country = ""
  def description(self):
    print("%s is %d from %s" %(self.name, self.age, self.country))

persona1 = Persona()

persona1.name = "Luis"
persona1.age = 12
persona1.country = "Portugal"

persona1.description()
```

#### Módulos
### Ejemplo de Código en MicroPython

```python
# Encender el LED en el pin 2
from machine import Pin
from time import sleep

led = Pin(2, Pin.OUT)

while True:
  led.value(not led.value())
  sleep(0.5)
```

### Read-Evaluate-Print Loop

Una ventaja de MicroPython es que puedes usar el **REPL** (_Read-Evaluate-Print Loop_) para escribir y ejecutar código directamente en la placa sin necesidad de estar subiendo y compilando el código como en Arduino. Esto hace que el proceso de prueba y depuración sea mucho más rápido, ya que puedes ejecutar comandos y ver los resultados inmediatamente.

```mermaid
flowchart LR
    READ --> EVAL
    EVAL --> PRINT
    PRINT --> READ
```

### Dispositivos que Soportan MicroPython

- [X] ESP32
- [X] ESP8266
- [X] PyBoard
- [X] Micro:Bit
- [X] Teensy 3.X
- [X] WiPy - Pycom
- [X] Adafruit Circuit Playground Express
- [X] Other ESP32/ESP8266 based boards
- [X] Raspberry Pi Pico

### Editor Thonny IDE

Se recomienda [Thonny](https://thonny.org) para trabajar con ESP32 y ESP8266.

## Control de Sensores y Actuadores

## Conectividad y Proyectos IoT

## Desarrollo de un Proyecto IoT completo

