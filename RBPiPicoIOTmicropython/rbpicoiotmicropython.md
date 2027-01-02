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
      - [Pines de Alimentación](#pines-de-alimentación)
      - [Pines de Entrada y Salida](#pines-de-entrada-y-salida)
      - [Pines del PWM](#pines-del-pwm)
      - [Pines Analógicos](#pines-analógicos)
      - [I2C](#i2c)
      - [SPI](#spi)
      - [UART](#uart)
    - [Características Placa RBPi Pico Disponibles](#características-placa-rbpi-pico-disponibles)
      - [Placa Verde RP2040 Pico W-2023](#placa-verde-rp2040-pico-w-2023)
      - [Placa Morada RP2040 USB-C de 30 GPIO](#placa-morada-rp2040-usb-c-de-30-gpio)
      - [Comparativa Placas Verde y Morada](#comparativa-placas-verde-y-morada)
      - [Variantes de RBPi Pico](#variantes-de-rbpi-pico)
    - [Firmaware de MicroPython en RBPi Pico](#firmaware-de-micropython-en-rbpi-pico)
      - [Prueba de Conexión RBPi Pico con IDE Thonny](#prueba-de-conexión-rbpi-pico-con-ide-thonny)
    - [LED Integrado](#led-integrado)
    - [Sensor de Temperatura Integrado](#sensor-de-temperatura-integrado)
    - [Pines de Depuración](#pines-de-depuración)
    - [Digital Outputs](#digital-outputs)
    - [Digital Input](#digital-input)
    - [Analog Input](#analog-input)
    - [Simulador WOKWI](#simulador-wokwi)
  - [Interupciones](#interupciones)
    - [Tipos de Interrupciones](#tipos-de-interrupciones)
      - [Tipos de Interrupciones Externas](#tipos-de-interrupciones-externas)
    - [Configurar IRQ](#configurar-irq)
    - [Interrupciones de Temporizador](#interrupciones-de-temporizador)
      - [La Clase Timer](#la-clase-timer)
      - [Combinar Interrupciones Externas y Timer](#combinar-interrupciones-externas-y-timer)
  - [I2C SCANER](#i2c-scaner)
    - [Pines I2C en RBPi Pico](#pines-i2c-en-rbpi-pico)
    - [Programas Ejemplos I2C en MicroPython](#programas-ejemplos-i2c-en-micropython)
    - [Bibliotecas LCD en MicroPython](#bibliotecas-lcd-en-micropython)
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

#### Pines de Alimentación

- $3V3(OUT)$ : Proporciona una salida de $3.3V$ que puede ser útil para alimentar circuitos externos.
- $VBUS$ : Entrada de alimentación por USB. Si alimentamos la RBPi Pico a través del puerto USB con $5V$, se obtendrán $5V$ en el pin $VBUS$.
- $VSYS$ : Es el voltaje de entrada principal del sistema. Valor mínimo $1.8V$ y el máximo es $5.5V$.
- $GND$ : todos están conectados entre sí.
- $3V3_EN$ : conectado al pin de habilitación del regulador SMPS, usado para el encendido y apagado del hardware (en LOW se reinicia la placa).
- $AND_REF$ : Voltaje de alimentación para los pines ADC.
- $AGND$ : Referencia de tierra para los pines ADC.
- $RUN$ : Pin de habilitación, en LOW, se reinicia el chip RP2040.

#### Pines de Entrada y Salida

De los 40 pines, 26 son GPIO programables de propósito general que pueden utiizarse para conectar periféricos.

Cuatro de estos pines $GPIO0, GPIO29$ no están expuestos en el encabezado de pines, ya que están dedicados a funciones internas de la placa:

- `GPIO29` : _Internal ADC (ADC3) for measuring VSYS_
- `GPIO25` : _Connected to the built-in onboarda LED (on the Pico)_
- `GPIO24` : _Indicator for VBUS presence_.
- `GPIO23` : _Controls on-board SMPS (Switched Power Mode Supply).

#### Pines del PWM

La RBPi Pico tiene 8 generadores de señales PWM independientes (_slices_), donde cada _slices_ tiene dos canales (A, B) lo que lo hace un total de 16 canales PWM.

La frecuencia de la señal PWM puede variar entre 8 MHz y 62.5 MHz, mientras el ucontrolador funciona a 125 MHz.

![alt text](/RBPiPicoIOTmicropython/proyectosRBPiPico/image3.png 'PWM RBPi Pico')

**PWM** es una modulación del ancho de pulso. Es una técnica que controla la potencia entregada a los dispositivos.

La misma salida **PWM** puede seleccionarse en dos pines GPIO. El $0A$ y el $0B$ trabajan a la misma frecuencia, lo mismo sucede con el $1A$ y el $1B$ y el resoto hasta el $6A$ y el $6B$. Las frecuencias son distintas entre cada par de números.

La clase `machine.PWM` sirve para manejar señales **PWM** en MicroPython. Después de crear el objeto como `led_pwm`. Ejemplos de código:

- `from machine import Pin, PWM`.
- `led_pwm = PWM(Pin(20))`.

Los métodos que posee la clase son:

- `led_pwm.freq(FREQUENCY)` : establece la frecuencia de la señal PWM.
- `led_pwm.duty_u16(DUTY_CYCLE)` : establece el ciclo de trabajo, con valor comprendido entre $0$ y $65535$ ($16 bit$).
- `led_pwm.deinit()` : apaga el PWM en el _slice_ que está usando el pin (en este ejemplo, es el GPIO 20, por lo que también detendrá el PWM en el GPIO 21 porque pertenece al mismo _slice_)

Programa ejemplo que muestra el brillo de un LED controlado por PWM:

```python
from machine import Pin, PWM
from time import sleep

led_pwm = PWM(Pin(5))   # salida para el LED
led_pwm.freq(500)       # 500 Hz
led_pwm.duty_u16(32768) # ciclo de trabajo al 50%
# 0     --> 0%
# 32768 --> 50%
# 65535 --> 100%
while True:
  sleep(1)  # mantiene el ciclo en ejecución
```

Programa ejemplo del uso del PWM y el ADC. Controlando el brillo del LED con el potenciómetro:

```python
from machine import Pin, PWM, ADC
from time import sleep

led_pwm = PWM(Pin(5)) # conexión del LED
pot = ADC(Pin(26))    # conexión del potenciómetro

led_pwm.freq(500)

while True:
  pot_value = pot.read_u16()
  led_pwm.duty_u16(pot_value)
  sleep(0.02)

  if pot_value > 50000:
    break # sale del bucle infinito cuando el valor supera 50000

led_pwm.deinit()
print("PWM STOP", pot_value)
```

Programa de ejemplo, control del brillo del LED de forma automática:

```python
from machine import Pin, PWM, ADC
from time import sleep

led_pwm = PWM(Pin(5)) # conexión del LED
led_pwm.freq(500)     # frecuencia 500 Hz
try:
  while True:
    # aumenta el brillo
    for duty in range(0, 65536, 1024):
      led_pwm.duty_u16(duty)
      sleep(0.02)
    
    # disminuir el brillo
    for duty_cycle in range(65535, 0, -1024):
      led_pwm.duty_u16(duty_cycle)
      sleep(0.02)

except KeyboardInterrupt:
  # detener PWM cuando se interrumpe el programa pulsando CTRL+C
  led_pwm.deinit()
  print("Programa detenido y PWM desactivado")

```

#### Pines Analógicos

La RBPi Pico dispone de un ADC de 12 bits con cuatro canales en un conjunto fijo de pines, más un sensor de temperatura interno adicional.

Se dispone de cinco canales ADC, aunque solo cuatro son accesibles: GPIO26, GPIO27, GPIO28, GPIO29. Los tres primeros pueden usarse para medir el nivel de voltaje de la fuente VSYS. El quinto canal ADC está conectado a un sensor de temperatura integrado.

- Resolución de 12 bits: transforma una señal analógica en un valor entre 0 y 4096.
- 4 canaes ADC en GPIO externos.
- GPIOs 26, 27 y 28: se pueden usar para leer el voltaje de salida de periféricos.
- GPIO29 puede medir el voltaje de entrada que alimenta la placa VSYS.
- Existe un quinto canal ADC conectado a un sensor de temperatura interno.

| ADC CHANNEL | GPIO | Function |
| ----------- | ---- | -------- |
| ADC0 | GPIO26 | _Read analog signals from peripherals_ |
| ADC1 | GPIO27 | _Read analog signals from peripherals_ |
| ADC2 | GPIO28 | _Read analog signals from peripherals_ |
| ADC3 | GPIO29 | _Measure voltage level of VSYS power supply_ |
| ADC4 | ------ | _Read built-in temperature sensor_ |

#### I2C

| **I2C Controller** | **SDA GPIO** | **SCL GPIO** |
| -------------- | --------- | --------- |
| **I2C0** | GPIO0, GPIO4, GPIO8, GPIO12, GPIO16, GPIO20 | GPIO1, GPIO5, GPIO9, GPIO13, GPIO17, GPIO21 |
| **I2C1** | GPIO2, GPIO6, GPIO10, GPIO14, GPIO18, GPIO26 | GPIO3, GPIO7, GPIO11, GPIO15, GPIO19, GPIO27 |

Trabaja con el _Acknalge_ (control de mensaje recibido/enviado).

#### SPI

Se pueden usar dos buses SPI en diferentes periféricos simultáneamente, pero no puedes usar dos buses en el mismo periférico al mismo tiempo.

Se pueden utilizar SPI en cualquiera de los pines SPI disponibles, pero los predeterminados son GPIO19(TX), GPIO18(SCK), GPIO17(CS) y GPIO16(RX).

En la RBPi Pico los SPI predeterminados son:

- $GPIO19(TX)$
- $GPIO18(SCK)$
- $GPIO17(CS)$
- $GPIO16(RX)$

La tabla siguiente, muestra los pines que se pueden utilizar para la comunicación SPI:

| **SPI Controller** | **RX GPIO** | **TX GPIO** | **CLK GPIO** | **CS GPIO** |
| -------------- | ------- | ------- | -------- | ------- |
| **SPI0** | GPIO0, GPIO4, GPIO16 | GPIO3, GPIO7, GPIO19 | GPIO2, GPIO6, GPIO18 | GPIO1, GPIO5, GPIO17 |
| **SPI1** | GPIO8, GPIO12 | GPIO11, GPIO15 | GPIO10, GPIO14 | GPIO9, GPIO13 |

#### UART

Se dispone de dos UART: $UART0$ y el $UART1$. Disponibles en los pines predeterminados $GPIO0 (TX)$ y $GPIO1 (RX)$.

En la RBPi Pico los UART predeterminados son:

- $GPIO0 (TX)$
- $GPIO1 (RX)$

La tabla siguiente indica los pines que puedes usar para la comunicación UART:

| **UART Interface** | **TX GPIO** | **RX GPIO** |
| ------------------ | ----------- | ----------- |
| **UART0** | GPIO0, GPIO12, GPIO16 | GPIO1, GPIO13, GPIO17 |
| **UART1** | GPIO4, GPIO8 | GPIO5, GPIO9 |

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

### LED Integrado

En la RBPi Pico viene incluido un LED en la placa.

- LED conectado a $GPIO25$.
- En RBPi Pico W se hace referencia a él como `LED` en MicroPython o `LED_BUILTIN` en Arduino.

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

### Sensor de Temperatura Integrado

En la RBPi Pico, el sensor incorporado se puede leer en el canal **ADC4**.

- Canal ADC4: El sensor no está conectado a un pin físico externo, sino internamente al quinto canal del conversor analógico-digital, accesible en MicroPython mediante $ADC (4)$.
- Se mide la temperatura del chip, a través del voltaje de un diodo interno, no la temperatura ambiente exacta. Por lo general, suele marcar entre $1ºC$ y $4ºC$ por encima de la temperatura del aire.
- El ADC de la Pico lee valores de 16 bits en MicroPython $(0 a 65535)$ con una referencia de $3.3V$. La referencia establece que a $27ºC$ el voltaje aproximado es $0.706V$, y cambia a razón de $-1.721 mV$ por cada grado Celsius que sube la temperatura.
- El voltaje de referencia $3.3V$ de la Pico tiene un ligero ruido. Para lecturas más estables, se toman varias lecturas seguidas y se calcula la media.

El siguiente script lee el sensor cada 2 segundos, convierte el valor a voltaje y aplica la fórmula oficial para mostrar la temperatura en grados Celsius en la consola de Thonny.

```python
from machine import ADC
import time

# Inicializamos el sensor de temperatura interno en el canal ADC 4
sensor_temp = ADC(4)

# Factor de conversión de lectura de 16 bits (0-65535) a voltaje (0-3.3V)
factor_conversion = 3.3 / 65535

print("Iniciando lectura del sensor interno...")

while True:
    # 1. Leer el valor crudo de 16 bits
    lectura = sensor_temp.read_u16()
    
    # 2. Convertir la lectura a voltaje
    voltaje = lectura * factor_conversion
    
    # 3. Aplicar la fórmula oficial de conversión a grados Celsius
    temperatura_c = 27 - (voltaje - 0.706) / 0.001721
    
    # Mostrar el resultado redondeado a 2 decimales
    print(f"Temperatura del chip: {temperatura_c:.2f} °C")
    
    # Esperar 2 segundos antes de la siguiente lectura
    time.sleep(2)
```

### Pines de Depuración

En RBPi Pico incluye pines de depuración, etiquetados como $SWDIO$ (_Serial Wire Debug I/O_), $GND$ y $SWCLK$ (_Serial Wire Debug Clock_) en la parte posterior de la placa.

### Digital Outputs

Los pines configurados como salida digital.

```python
# importamos la librería y el objeto PIN
from machine import Pin
from utime import sleep

# configurar el PIN 5 como salida
led = Pin(5, Pin.OUT)

while True:
  # activar PIN 5 
  led.value(1)
  # tiempo en segundos
  sleep(1)
  # desactivar PIN 5
  led.value(0)
  sleep(1)

  # toggle = NOT ; se niega a sí mismo
  led.toggle()
```

### Digital Input

Los pines configurados como entradas digitales.

```python
# Configuramos pin de entreda
button = Pin(21, Pin.IN)

# opción pin de entrada con resistencia interna
button = Pin(2, Pin.IN, Pin.PULL_UP)

# opción pin de entrada sin resistencia interna
button = Pin(3, Pin.IN, Pin.PULL_DOWN)
```

![alt text](/RBPiPicoIOTmicropython/proyectosRBPiPico/image4.png 'Configuración de PULL_UP, PULL_DOWN')

>[!TIP]
> Después de declarar una entrada, se usa el método `value()` en el objeto Pin sin pasar ningún argumento.
> Utilizando la siguiente expresión: `button.value()`.

Ejemplo de script pin configurado como entrada y pulsador conectado al pin GPIO0 con resistencia externa:

```python
# Envía 0 mientras el pulsaor no se pulsa. Envía 1 si el pulsador se presiona
from machine import Pin
from time import sleep

button = Pin(0, Pin.IN)

while True:
    print(button.value())
    if button.value() == 1:
      print("Pulsador presionado")
    sleep(0.5)
```

En el siguiente ejemplo se utilizan dos botones:

```python
from machine import Pin
from time import sleep

button1 = Pin(0, Pin.IN, Pin.PULL_UP)
button2 = Pin(6, Pin.IN, Pin.PULL_DOWN)

while True:
  print("Estado pulsador_1 (Pin 0): ", button1.value())
  print("Estado pulsador_2 (Pin 6): ", button2.value())
  print("********")
  sleep(0.5)
```

Ejemplo de un Pin de entrada conectado a un pulsado y otro Pin de salida conectado a un LED:

```python
from machine import Pin
from time import sleep

led20 = Pin(20, Pin.OUT)
button21 = Pin(21, Pin.IN, Pin.PULL_DOWN)

while True:
  if button21.value() == 1:
    led20.value(1)
  else:
    led20.value(0)
  
  sleep(0.5)
  print("Estado del pulsador: ", button21.value())
```

### Analog Input

La RBPi Pico tiene un ADC de 12 bits con 4 canales en un conjunto fijo de pines. Puede transformar una señal analógica en una señal digital con un número que varía entre 0 y $2^{12} - 1 = 4095$.

>[!TIP]
> En MicroPython el número de 16 bits varía entre 0 y 65535.
> Tiene 5 canales de ADC, pero solo 4 son accesibles: GPIO26, GPIO27, GPIO28, GPIO29
> Los tres GPIO (26, 27, 28) se usan para leer voltajes de periféricos, y GPIO29 se usa para medir nivel de voltaje del suministro VSYS.

Programa ejemplo lectura de valor analógico simulado con un potenciómetro:

```python
from machine import Pin, ADC
from time import sleep

pot = ADC(Pin(26))

while True:
  # read value 0-65535 with voltage range 0.0v - 3.3v
  pot_value = pot.read_u16()

  # conversión de valores del potenciómetro a voltios
  pot_value = pot_value * 3.3 / 65535
  print(pot_value, "V")

  # conversión de valores del potenciómetro a grados
  # pot_value = pot_value * 100 / 65535
  #print(pot_value, "ºC")

  sleep(0.1)
```

Programa que permite el encendido y apagado de un LED según el tiempo que varía con el potenciómetro:

```python
from machine import Pin, ADC
from time import sleep

pot = ADC(Pin(26))
led = Pin(5,Pin.OUT)

while True:
  pot_value = pot.read_u16()

  led.value(1)
  sleep(pot_value * 0.000003)
  led.value(0)
  sleep(pot_value * 0.000003)
```

### Simulador WOKWI

[WOKWI](https://wokwi.com/) _World's most advanced ESP32 simulator_.

## Interupciones

Las interrupciones proporcionan mecanismos para responder a eventos, permitiendo reacciones rápidas a cambios sin necesidad de hacer un sondeo continuo.

El uso de interrupciones de temporizadores es especialmente útil para hacer que algo ocurra periódicamente o despúes de un periodo predefinido sin tener que revisar constantemente el tiempo transcurrido.

### Tipos de Interrupciones

- **Interrupciones Externas**: Se activan por señales externas y son de harware, estando asociadas con un GPIO específico. Cuando cambia el estado del pin, se activará una tarea.
- **Interrupciones Temporizadas**: Se inician en base a intervalos de tiempo, permitiendo acciones periódicas. Utilizan el temporizador del hardware de la placa para activar funciones de manera regular.

>[!TIP]
> Las interrupciones externas se configuran para: flancos de subida o para los flancos de baja.

#### Tipos de Interrupciones Externas

1. Interrupciones por **Flanco de Subida**: Cuando la señal cambia de 0 a 1. Usadas para detectar eventos como es presionar un botón.
2. Interrupciones por **Flanco de Bajada**: Cuando la señal cambia de 1 a 0. Útiles para detectar la liberación de un botón.
3. Interrupciones por **Ambos Flancos**: Se disparan en ambos cambios de estado.

![alt text](/RBPiPicoIOTmicropython/proyectosRBPiPico/image5.png 'Esquema conexión para FS o FB')

### Configurar IRQ

El módulo _machine_ es el que necesitas para trabajar con interrupciones en MicroPython.

- Flanco de Subida `Pin.IRQ_RISING` :  se activa cuando el voltaje del pin cambia de bajo a alto.
- Flanco de Bajada `Pin.IRQ_FALLING` : se activa cuando el voltaje del pin cambia de alto a bajo.

Programa de ejemplo de interrupción por Flanco de Subida:

```python
# pulsador conectado al GPIO14 y la otra entrada a 3.3V
from machine import Pin

button = Pin(14, Pin.IN, Pin.PULL_DOWN) # con resistencia pull-down detecta F.S.

# definición de variable global para usar dentro de la función
global num
num = 0

# función que se ejecuta al iniciar la interrupción
def flanco_subida(pin):
  global num  # se tiene que repetir aquí la declaración
  num = num + 1
  print("Flanco de subida detectado", num)

# configurar la interrupción para el flanco de subida
button.irq(trigger = Pin.IRQ_RISING, handler = flanco_subida)

while True:
  pass  # mantiene el programa en ejecución
```

Programa de ejemplo de interrupción por Flanco de Bajada:

```python
# pulsador conectado al GPIO14 y otra entrada a GND
from machine import Pin

button = Pin(14, Pin.IN, Pin.PULL_UP) # con resistencia pull-up detecta F.B.

global i
i = 0

# función que se ejecuta al iniciar la interrupción
def flanco_bajada(pin):
  global i
  i = i + 1
  print("Flanco de Bajada detectado", i)

button.irq(trigger=Pin.IRQ_FALLING, handler = flanco_bajada)

while True:
  pass
```

### Interrupciones de Temporizador

El módulo _machine_ incluye la clase _Timer_ que proporciona métodos para ejecutar una función de _callbacks_ periódicamente  dentro de un periodo dado, o una sola vez después de un retraso predefinido.

Se utiliza para programar eventos o ejecutar tareas periódicas sin tener que verificar constantemente el tiempo transcurrido.

#### La Clase Timer

Para crear el _Timer_:

- `from machine import Timer`.
- `my_timer = Timer(id)`.
- `my_timer.init(mode = Timer.ONE_SHOT, period=1000, callback=timer_callback)`.
- `my_timer.init(mode = Timer.PERIODIC, period=1000, callback=timer_callback)`.

Programa de ejemplo interrupción con temporizador:

```python
# LED conectado al pin 7
from machine import Pin, Timer

led = Pin(7, Pin.OUT)

timer = Timer(-1)

def activar_led(timer):
  led.value(not led.value())

timer.init(period=500, mode=Timer.PERIODIC, callback=activar_led)

while True:
  pass
```

Programa de ejemplo de parpadeo de múltiples LED a diferentes frecuencias:

```python
# LED en GPIO5 y en GPIO6
from machine import Pin, timer

led1 = Pin(5, Pin.OUT)
led2 = Pin(6, Pin.OUT)

timer1 = Timer(-1)
timer2 = Timer(-1)

def activa_led1(timer):
  led1.value(not led1.value())
  print("led-1 on")

def activa_led2(timer):
  led2.value(not led2.value())
  print("led-2 on")

timer1.init(pediod=500, mode=Timer.PERIODIC, callback=activa_led1)
timer2.init(pediod=100, mode=Timer.PERIODIC, callback=activa_led2)

# ONSHOOT en lugar de PERIODIC se activa una sola vez

while True:
  pass
```

#### Combinar Interrupciones Externas y Timer

Con el siguiente ejemplo, tras pulsar un botón se llama a la interrupción externa; para luego ejecutar una interrupción por tiempo.

```python
from machine import Pin, Timer
from time import sleep

global numero
numero = 0

boton = Pin(14, Pin.IN, Pin.PULL_DOWN)

led1 = Pin(5, Pin.OUT)
led2 = Pin(6, Pin.OUT)

timer1 = Timer(-1)
timer2 = Timer(-1)

def flanco_subida(pin):
  print("Activo por flanco de subida", numero)

boton.irq(trigger=Pin.IRQ_RISING, handler=flanco_subida)

def activar_led1(timer):
  led1.value(not led1.value())

def activar_led2(timer):
  led2.value(not led2.value())

timer1.init(period=2000, mode=Timer.PERIODIC, callback=activar_led1)
timer2.init(period=2000, mode=Timer.PERIODIC, callback=activar_led2)

while True:
  numero = numero + 1
  print("Bucle principal ", numero)
  sleep(1)
```

## I2C SCANER

Utiliza dos líneas para la comunicación: `SDA`, `SCL`. Con un máximo de 128 sensores conectados.

El I2C trabaja con direcciones asignadas a los sensores (_esclavos_) donde la RBPi Pico sería el _master_.

### Pines I2C en RBPi Pico

Los pines `I2C` predeterminados son:

- `GPIO 4 (SDA)`.
- `GPIO 5 (SCL)`.

En RBPi Pico existen dos periféricos I2C disponibles: `I2C1` y el `I2C0`. Pudiendo usarse dos buses diferentes `I2C0` e `I2C1` simultáneamente, pero no se pueden usar dos `I2C1` o dos `I2C2` al mismo tiempo.

La siguiente tabla muestra los pines para la comunicación `I2C`.

| **I2C** | **SDA GPIOs** | **SCL GPIOs** |
| ------- | ------------- | ------------- |
| **I2C0** | GPIO0, GPIO4, GPIO8, GPIO12, GPIO16, GPIO20 | GPIO1, GPIO5, GPIO9, GPIO13, GPIO17, GPIO21 |
| **I2C1** | GPIO2, GPIO6, GPIO10, GPIO14, GPIO18, GPIO26 | GPIO3, GPIO7, GPIO11, GPIO15, GPIO19, GPIO27 |

### Programas Ejemplos I2C en MicroPython

Programa de ejmplo, para encontrar la dirección hexadecimal de un periféricos I2C:

```python
# SCANER I2C para dirección HEX
from machine import Pin, SoftI2C

i2c = SoftI2C(scl=Pin(5), sda=Pin(4))

print('I2C SCANNER')
dispositivos = i2c.scan()

if len(dispositivos) == 0:
  print("No encontrado ningún dispositivo I2C")
else:
  print("Dispositivos I2C entrontrados: ", len(dispositivos))

for un_dispo in dispositivos:
  print("Dirección hexadecimal del dispositivo I2C es: ", hex(un_dispo))
```

Programa de ejemplo con pantallas LCD y conexión en I2C:

```python
# Pantallas LCD con I2C
# SCL --> GPIO 5
# SDA --> GPIO 4
# VCC --> VBUS (5V)
# GND --> GND
```

### Bibliotecas LCD en MicroPython

Se requiere del uso de dos librerías: `api.py` y `lcd.py`, ambas disponibles en GitHub. Para instalarlas en IDE Thonny, seguir los siguientes pasos:

1. Copiar el fichero y guardar en la RBPi Pico como: [lcd_api.py](/RBPiPicoIOTmicropython/proyectosRBPiPico/lcd_api.py).
2. Copiar el fichero y guardar en la RBPi Pico como: [pico_i2c_lcd.py](/RBPiPicoIOTmicropython/proyectosRBPiPico/pico_i2c_lcd.py).
3. Ambos ficheros, se tienen que agregar al proyecto.

Programa de ejemplo, para mostrar cómo se trabaja con pantallas LCD:

```python
from machine import Pin, SoftI2C
from pico_i2c_lcd import I2cLcd
from time import sleep

I2C_ADDR = 0x27   # dirección HEX del dispositivo I2C
I2C_NUM_ROWS = 2  # filas del LCD
I2C_NUM_COLS = 16 # columnas del LCD

i2c = SoftI2C(sda=Pin(4), scl=Pin(5), freq=400000)  # F = 400 KHz

lcd = I2cLcd(i2c, I2C_ADDR, I2C_NUM_ROWS, I2C_NUM_COLS)

lcd.putstr('Funcionando OK')  # añadir texto en LCD
lcd.clear()                   # borrar 
lcd.move_to(0,1)              # posición del cursor COLUMNA, FILA
```

Programa de ejemplo, mostrando un texto estático en la pantalla LCD:

```python
# GPIO 4 --> SDA
# GPIO 5 --> SCL
from machine import Pin, SoftI2C
from pico_i2c_lcd import I2cLcd
from time import sleep

I2C_ADDR = 0x27   # dirección HEX del dispositivo I2C
I2C_NUM_ROWS = 2  # filas del LCD
I2C_NUM_COLS = 16 # columnas del LCD

i2c = SoftI2C(sda=Pin(4), scl=Pin(5), freq=400000)  # F = 400 KHz
lcd = I2cLcd(i2c, I2C_ADDR, I2C_NUM_ROWS, I2C_NUM_COLS)

try:
  while True:
    lcd.clear()
    lcd.putstr("Texto en I Fila")
    sleep(2)
    lcd.clear()
    lcd.move_to(0,1)  # COLUMNA, FILA => indica segunda fila
    lcd.putstr("Texto en II Fila")
    sleep(2)
except KeyboardInterrupt:
  lcd.backlight_off()
  lcd.display_off()
```

- - -

## Control de Sensores y Actuadores

- - -

## Conectividad y Proyectos IoT

- - -

## Desarrollo de un Proyecto IoT completo

