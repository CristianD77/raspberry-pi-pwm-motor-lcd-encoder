# Raspberry Pi PWM Motor LCD Encoder

Proyecto académico desarrollado con Raspberry Pi para el control de un motor DC mediante PWM, utilizando una pantalla LCD 16x2, un encoder y un botón de pausa.

El sistema permite configurar la velocidad del motor, seleccionar el sentido de giro y establecer el número de vueltas que debe realizar. La cantidad de vueltas se determina mediante los pulsos generados por el encoder.

## Descripción

El proyecto implementa una interfaz de control mediante teclado y una pantalla LCD 16x2.

A través del sistema de navegación se pueden configurar diferentes parámetros del motor:

* Velocidad de funcionamiento mediante PWM.
* Sentido de giro: derecha o izquierda.
* Número de vueltas.
* Pausa temporal durante el funcionamiento.
* Visualización del número de vueltas realizadas.
* Detención automática al alcanzar el número de vueltas configurado.

La Raspberry Pi controla el motor mediante un puente H y recibe los pulsos del encoder para realizar el conteo de vueltas.

## Características

* Control de velocidad del motor mediante PWM.
* Control de giro hacia adelante y hacia atrás.
* Conteo de vueltas mediante encoder.
* Configuración del número de vueltas.
* Pantalla LCD 16x2 para mostrar información del sistema.
* Interfaz de navegación mediante teclado.
* Botón de pausa durante el funcionamiento.
* Detención automática del motor al completar las vueltas configuradas.

## Tecnologías utilizadas

* **Python**
* **Raspberry Pi**
* **GPIO Zero**
* **RPi.GPIO**
* **Adafruit CharLCD**
* **PWM**
* **LCD 16x2**
* **Motor DC**
* **Encoder**
* **Puente H L293D**

## Hardware

* Raspberry Pi
* Motor DC
* Encoder
* Pantalla LCD 16x2
* Puente H L293D
* Botón
* Fuente de alimentación de 9 V
* Resistencias
* Protoboard
* Cables de conexión

## Conexiones

El proyecto utiliza los siguientes GPIO de la Raspberry Pi:

| GPIO    | Función             |
| ------- | ------------------- |
| GPIO 16 | Botón de pausa      |
| GPIO 25 | LCD RS              |
| GPIO 24 | LCD Enable          |
| GPIO 23 | LCD D4              |
| GPIO 17 | LCD D5              |
| GPIO 18 | LCD D6              |
| GPIO 22 | LCD D7              |
| GPIO 21 | Control del motor   |
| GPIO 20 | Control del motor   |
| GPIO 26 | Entrada del encoder |

El motor DC se controla mediante un puente H L293D, mientras que el encoder proporciona los pulsos utilizados para determinar el número de vueltas realizadas.

## Diagrama de conexiones

![Diagrama de conexiones](diagrama_conexiones.png)

## Funcionamiento

Al iniciar el programa, la pantalla LCD muestra el menú principal:

```text
PWM
Sentido de giro
```

El usuario puede desplazarse por las opciones mediante el teclado y utilizar la tecla Enter para seleccionar una función.

### Control de velocidad

El sistema permite seleccionar diferentes niveles de velocidad:

* 10 %
* 20 %
* 30 %
* 40 %
* 50 %
* 60 %
* 70 %
* 80 %
* 90 %
* 100 %

La velocidad seleccionada se utiliza para controlar el motor mediante PWM.

### Sentido de giro

El usuario puede seleccionar:

* **Derecha**
* **Izquierda**

La dirección se controla mediante las entradas del puente H conectadas a la Raspberry Pi.

### Número de vueltas

El usuario puede establecer la cantidad de vueltas que debe realizar el motor.

Durante el funcionamiento, el encoder genera pulsos que son detectados por la Raspberry Pi mediante GPIO 26. Cada pulso es utilizado para actualizar el contador de vueltas.

La pantalla LCD muestra información sobre el número de vueltas configuradas y las vueltas realizadas.

### Pausa

El sistema dispone de un botón conectado al GPIO 16. Al activarlo, se ejecuta una pausa de cinco segundos y posteriormente el programa continúa con el funcionamiento.

### Finalización

Cuando el contador alcanza el número de vueltas configurado:

1. El motor se detiene.
2. La pantalla muestra el mensaje de finalización.
3. El contador se reinicia.
4. El sistema vuelve al menú principal.

## Instalación

Las librerías utilizadas por el proyecto incluyen:

```bash
pip install gpiozero
```

También se requiere la biblioteca `Adafruit_CharLCD` y los módulos de Raspberry Pi utilizados por el proyecto.

## Ejecución

Desde la Raspberry Pi:

```bash
python3 motor_lcd_encoder.py
```

El programa inicia la interfaz de control y queda esperando la interacción del usuario mediante el teclado.

## Estructura del proyecto

```text
raspberry-pi-pwm-motor-lcd-encoder/
│
├── motor_lcd_encoder.py
├── diagrama_conexiones.png
└── README.md
```

## Contexto

Este proyecto fue desarrollado como un ejercicio académico para aplicar conceptos de programación en Python, control de motores, PWM, lectura de encoder, manejo de pantallas LCD y control de dispositivos mediante los GPIO de una Raspberry Pi.

## Nota

El código corresponde a una implementación académica realizada anteriormente y se conserva como referencia de aprendizaje y como parte del portafolio de proyectos.
