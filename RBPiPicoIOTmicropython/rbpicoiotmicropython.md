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
    - [Características Generales Placa RBPi Pico W](#características-generales-placa-rbpi-pico-w)
    - [Características Placa RBPi Pico Disponibles](#características-placa-rbpi-pico-disponibles)
      - [Placa Verde RP2040 Pico W-2023](#placa-verde-rp2040-pico-w-2023)
      - [Placa Morada RP2040 USB-C de 30 GPIO](#placa-morada-rp2040-usb-c-de-30-gpio)
      - [Comparativa Placas Verde y Morada](#comparativa-placas-verde-y-morada)
      - [Variantes de RBPi Pico](#variantes-de-rbpi-pico)
    - [Firmaware de MicroPython en RBPi Pico](#firmaware-de-micropython-en-rbpi-pico)
      - [Prueba de Conexión RBPi Pico con IDE Thonny](#prueba-de-conexión-rbpi-pico-con-ide-thonny)
    - [Ejemplo de Script LED Integrado](#ejemplo-de-script-led-integrado)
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

Un módulo es un archivo que contiene un conjunto de clases y funciones; también se llama **biblioteca**.

Se pueden crear los propios módulos o utilizar módulos ya creados de la biblioteca estándar de Python.

En MicroPython, solo viene con un pequeño subconjunto de la biblioteca estándar de Python, pero incluye un conjunto de módulos para controlar GPIO, hacer conexiones de red, entre otros.

Para realizar la llamada de los módulos: `import nombre_modulo`.

```python
# importamos todos los módulos
import machine

# importamos un módulo específico
from machine import Pin
```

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

### Características Generales Placa RBPi Pico W

- Utiliza el chip RP2040.
- No utiliza un sistema operativo.
- Diseñada para controlar a través de sus GPIO, similar a ESP32.
- 2 MB de memoria Flash.
- CPU doble con núcleo ARM CORTEX a 133 MHz.
- 264 kB de SRAM.
- 2 MB de Flash QSPI.
- Interfaz inalámbrica de 2,4 GHz (802.11n)
- Micro-USB B para alimentación y programación.
- Puerto depuración Serial Wire Debug SWD de 3 pines.
- 40 pines GPIO.
- 26 GPIO (GP-In-Out) son programables para conexión de periféricos.
- 2x UART
- 2x I2C
- 2x SPI
- 16 canales PWM
- 4 pines ACD (12 bits, 500 kps)
- V = 3.3 v

### Características Placa RBPi Pico Disponibles

![RBPi Pico](/RBPiPicoIOTmicropython/proyectosRBPiPico/raspberrypipico.jpg)

#### Placa Verde RP2040 Pico W-2023

Es una variante de la Raspberry Pi Pico W con un diseño alternativo.

Sus elementos identificativos son:

- Microcontrolador Raspberry Pi RP2040.
- Antena inalámbrica integrada en el circuito impreso, visible en la parte inferior como una pista dorada en zigzag.
- Chip de comunicaciones inalámbricas independiente.
- Conector USB tipo C.
- Dos pulsadores.
- Conexión DEBUG de tres contactos en la zona central.
- 40 contactos laterales.
- Conectividad inalámbrica: Sí.

La Pico W oficial dispone de Wi-Fi de 2,4 GHz y Bluetooth 5.2 mediante el chip Infineon CYW43439. Sin embargo, en esta variante es necesario identificar el chip de radio para confirmar los protocolos compatibles.

La documentación de ESPHome identifica expresamente las placas con la denominación RP2040 Pico W-2023 como variantes que utilizan un ESP8285 o similar en lugar del CYW43439 original.
Smart Home Made Simple+2

Por tanto, la identificación más probable de tu placa verde es RP2040 + ESP8285:

- Wi-Fi 2,4 GHz: sí.
- Wi-Fi 802.11 b/g/n: sí.
- Wi-Fi 5 GHz: no.
- Bluetooth: no, si monta el ESP8285.
- Bluetooth BLE: no, si monta el ESP8285.

#### Placa Morada RP2040 USB-C de 30 GPIO

Se trata de una variante no oficial de la Raspberry Pi Pico, de diseño similar a las placas RP2040 de WeAct Studio o similar.

Sus elementos identificativos son:

- Microcontrolador RP2040.
- Conector USB tipo C.
- Pulsador BOOTSEL.
- Chip de memoria flash externa.
- Cuatro entradas analógicas accesibles (A0, A1, A2 y A3).
- Conector inferior de depuración SWD de cuatro pines.
- Distribución de GPIO diferente a la Raspberry Pi Pico original.
- Conectividad inalámbrica: No

#### Comparativa Placas Verde y Morada

| Características | Verde | Morada |
| --------------- | ----- | ------ |
| Modelo | RP2040 Pico W-2023 | RP2040 USB-C |
| Microcontrolador | RP2040 | RP2040 |
| Procesador | ARM Cortex-M0+ | ARM Cortex-M0+ |
| Núcleos | 2 | 2 |
| Frecuencia nominal máxima | 133 MHz | 133 MHz |
| RAM | 264 KB | 264 KB |
| Chip inalámbrico | Probable ESP8285 | No |
| Wi-Fi 2,4 GHz | Sí | No |
| Wi-Fi 5 GHz | No | No |
| Bluetooth | Probablemente no | No |
| Bluetooth BLE | Probablemente no | No |
| USB-C | Sí | Sí |
| Antena integrada | Sí | No |
| MicroPython | Sí | Sí |
| Arduino IDE | Sí | Sí |
| Fabricación oficial Raspberry Pi | No | No |

La placa verde, aunque lleva la denominación Pico W, no es necesariamente compatible con las bibliotecas inalámbricas de la Raspberry Pi Pico W original.

Si monta el ESP8285, la comunicación inalámbrica se realiza normalmente mediante UART y comandos AT. Por tanto, instalar el firmware oficial de MicroPython para Pico W no garantiza que funcione el Wi-Fi.

Puedes consultar estas referencias específicas:

- RP2040 Pico W-2023 en el foro oficial de Raspberry Pi.
- Programación de la RP2040 Pico W-2023.
- Documentación oficial de Raspberry Pi Pico.

Conclusión: utilizaría la placa verde para proyectos de IoT, servidores web, domótica y transmisión inalámbrica de datos, y la morada para proyectos de robótica, automatización, sensores y control electrónico sin conectividad inalámbrica.

#### Variantes de RBPi Pico

Existen dos variantes principales de la placa RBPi Pico:

- RBPi Pico, RBPi Pico H: sin conectividad inalámbrica (sin WiFi ni Bluetooth)
- RBPi Pico W: incluye conectividad inalámbrica.

### Firmaware de MicroPython en RBPi Pico

Tras la conexión del cable MicroUSB-C y con el programa Thonny disponible, se debe pulsar el botón `BOOTSET` disponible en la placa RBPi Pico.

Los pasos usando el IDE Thonny son:

1. Clic en `Herramientas>Opciones...`.
2. Pestaña `Intérprete`. Seleccionar `MicroPython (Raspberry Pi Pico)` y la opción `Intentar detectar de forma automática`. Clic en `Instala o actualiza MicroPython`.
3. En la RBPi Pico, se debe pulsar el botón BOOTSEL, para que IDE Thonny detecte la placa.
4. Tras hacer clic en botón OK, en la nueva pestaña de Instalar MicroPython, en la opción _Variante MicroPython_ seleccionar: `Raspberry Pi + Pico W/Pico WH` y seleccionar la versión. Clic en INSTALAR.
5. Clic en CERRAR.

![alt text](/RBPiPicoIOTmicropython/proyectosRBPiPico/image.png 'Proceso de instalación IDE Thonny')

#### Prueba de Conexión RBPi Pico con IDE Thonny

En el terminal del IDE Thonny, estando la RBPi conectada, en la parte inferior mostrará el puerto de conexión usado. Escribir en el terminal la palabra `help()`.

![alt text](/RBPiPicoIOTmicropython/proyectosRBPiPico/image2.png 'Muestra el resultado de help()')

Otra prueba de que se instaló bien el MicroPython en IDE Thonny es escribir el comando: `print("Hola mundo")`. Si responde, está instalado correctamente.

### Ejemplo de Script LED Integrado

El siguiente script sirve para activar el LED integrado de la placa:

```python
# Código para RBPi Pico
from machine import Pin
from time import sleep
led = Pin(25, Pin.OUT)
while True:
  led.value(not led.value())
  sleep(0.5)
```

Este código no funciona en la placa RBPi Pico color verde.

```python
# RBPi Pico W
from machine import Pin
from time import sleep
led = Pin('LED', Pin.OUT)
while True:
  led.value(not led.value())
  sleep(0.5)
```

La alternativa dentro del `while` es:

- `led.value(0)`
- `sleep(0.5)`
- `led.value(1)`
- `sleep(0.5)`

El código se puede guardar, tanto en la RBPi Pico como en el PC.


- - -

## Control de Sensores y Actuadores

- - -

## Conectividad y Proyectos IoT

- - -

## Desarrollo de un Proyecto IoT completo

