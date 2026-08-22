from time import sleep
from gpiozero import Button
import Adafruit_CharLCD as LCD
import RPi.GPIO as GPIO
from signal import pause
import curses
import getch
from gpiozero import Motor

# boton
boton = Button(16)

# LCD
lcd_rs = 25
lcd_en = 24
lcd_d4 = 23
lcd_d5 = 17
lcd_d6 = 18
lcd_d7 = 22
lcd_backlight = 2

# GPIO 26 set up as input. It is pulled up to stop false signals
GPIO.setmode(GPIO.BCM)
GPIO.setup(26, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

# motor
motor = Motor(21, 20)

# Define LCD column and row size for 16x2 LCD.
lcd_columns = 16
lcd_rows = 2

lcd = LCD.Adafruit_CharLCD(lcd_rs, lcd_en, lcd_d4, lcd_d5, lcd_d6, lcd_d7, lcd_columns, lcd_rows, lcd_backlight)

# lcd.set_cursor(0,0) C,F
lcd.show_cursor(1)  # habilita el cursor
lcd.blink(1)        # pestañea cursor

# teclado
teclado = curses.initscr()
teclado.keypad(True)


# pantallas
def pantalla1():
    lcd.clear()
    lcd.set_cursor(0, 0)
    lcd.message("PWM")
    lcd.set_cursor(0, 1)
    lcd.message("Sentido de giro")

def pantalla2():
    lcd.clear()
    lcd.set_cursor(0, 0)
    lcd.message("Sentido de giro")
    lcd.set_cursor(0, 1)
    lcd.message("Numero de vueltas")

def PWM():
    lcd.clear()
    lcd.set_cursor(0, 0)
    lcd.message("Velocidad: ")
    curses.endwin()
    PWM1()

def PWM1():
    global speed
    velocidad = int(input("a: "))
    if velocidad == 10:
        speed = 0.23
        lcd.set_cursor(0, 1)
        lcd.message("10%")
    elif velocidad == 20:
        speed = 0.3
        lcd.set_cursor(0, 1)
        lcd.message("20%")
    elif velocidad == 30:
        speed = 0.4
        lcd.set_cursor(0, 1)
        lcd.message("30%")
    elif velocidad == 40:
        speed = 0.5
        lcd.set_cursor(0, 1)
        lcd.message("40%")
    elif velocidad == 50:
        speed = 0.6
        lcd.set_cursor(0, 1)
        lcd.message("50%")
    elif velocidad == 60:
        speed = 0.7
        lcd.set_cursor(0, 1)
        lcd.message("60%")
    elif velocidad == 70:
        speed = 0.8
        lcd.set_cursor(0, 1)
        lcd.message("70%")
    elif velocidad == 80:
        speed = 0.9
        lcd.set_cursor(0, 1)
        lcd.message("80%")
    elif velocidad == 90:
        speed = 0.95
        lcd.set_cursor(0, 1)
        lcd.message("90%")
    elif velocidad == 100:
        speed = 1
        lcd.set_cursor(0, 1)
        lcd.message("100%")
    else:
        lcd.clear()
        lcd.set_cursor(0, 0)
        lcd.message("Vuelva a intentar")
    curses.initscr()

def vueltas():
    global vuelt
    global caso
    lcd.clear()
    lcd.set_cursor(0, 0)
    lcd.message("d vueltas:")
    curses.endwin()
    caso = str(input("vueltas: "))
    lcd.set_cursor(0, 1)
    lcd.message(str(caso))
    vuelt = int(caso)
    sleep(1)

def boton1():
    bandera = 0
    while True:
        bandera += 1
        lcd.clear()
        lcd.set_cursor(0, 0)
        lcd.message("Pausa")
        lcd.set_cursor(0, 1)
        localsda = bandera
        b = str(localsda)
        lcd.message(b + " sg")
        sleep(1)
        if bandera == 5:
            bandera = 0
            break

boton.when_pressed = boton1

# variables
ENTER = 0
cursor = 1
sentact = 1
vuelt = 0
speed = 0
cuenta = 0

# pantalla de encendido
lcd.set_cursor(0, 0)
lcd.message("PWM")
lcd.set_cursor(0, 1)
lcd.message("Sentido de giro")
lcd.set_cursor(15, 0)
lcd.message("<")

# PMAIN / Bucle principal
while True:
    key = teclado.getch()
    if key == curses.KEY_UP:
        print("Presiono arriba\n\r")
        cursor += 1
    if key == curses.KEY_DOWN:
        print("Presiono abajo\n\r")
        cursor -= 1
    if key == curses.KEY_ENTER or key in [10, 13]:
        print("Presiona enter\n\r")
        ENTER += 1

    # PWM
    if cursor == 1:
        pantalla1()
        lcd.set_cursor(15, 0)
        lcd.message("<")
        if ENTER == 1:
            ENTER = 0
            PWM()
            sleep(1)
        pantalla1()
        lcd.set_cursor(15, 0)
        lcd.message(" ")

    # Regreso
    if cursor == 2:
        cursor = 1

    # SENTIDO DE GIRO (Cursor 0)
    if cursor == 0:
        pantalla1()
        lcd.set_cursor(15, 1)
        lcd.message("<")
        if ENTER == 1:
            ENTER = 0
            while True:
                sent = getch.getche()
                if sent == 'd':
                    lcd.clear()
                    lcd.set_cursor(0, 0)
                    lcd.message("DERECHA")
                    sleep(1)
                    pantalla1()
                    cursor = 1
                    lcd.set_cursor(15, 0)
                    lcd.message(" ")
                    sentact = 1
                    break
                if sent == 'i':
                    lcd.clear()
                    lcd.set_cursor(0, 1)
                    lcd.message("IZQUIERDA")
                    sleep(1)
                    pantalla1()
                    cursor = 1
                    lcd.set_cursor(15, 0)
                    lcd.message(" ")
                    sentact = -1
                    break

    # SENTIDO DE GIRO (Cursor -1)
    if cursor == -1:
        pantalla2()
        lcd.set_cursor(15, 0)
        lcd.message("<")
        if ENTER == 1:
            ENTER = 0
            while True:
                sent = getch.getche()
                if sent == 'd':
                    lcd.clear()
                    lcd.set_cursor(0, 0)
                    lcd.message("DERECHA")
                    sleep(1)
                    pantalla1()
                    cursor = 1
                    lcd.set_cursor(15, 0)
                    lcd.message(" ")
                    sentact = 1
                    break
                if sent == 'i':
                    lcd.clear()
                    lcd.set_cursor(0, 1)
                    lcd.message("IZQUIERDA")
                    sleep(1)
                    pantalla1()
                    cursor = 1
                    lcd.set_cursor(15, 0)
                    lcd.message(" ")
                    sentact = -1
                    break

    # NUMERO DE VUELTAS
    if cursor == -2:
        pantalla2()
        lcd.set_cursor(15, 1)
        lcd.message("<")
        if ENTER == 1:
            ENTER = 0
            vueltas()
            if sentact == 1:
                motor.forward(speed)
                while True:
                    lcd.clear()
                    lcd.set_cursor(0, 0)
                    lcd.message("vueltas: " + caso)
                    lcd.set_cursor(0, 1)
                    lcd.message(str(cuenta))
                    GPIO.wait_for_edge(26, GPIO.FALLING)
                    print("Vuelta: " + str(cuenta))
                    if boton.is_pressed:
                        boton1()
                    if cuenta == vuelt:
                        motor.stop()
                        lcd.clear()
                        lcd.message("Fin de\nlas vueltas")
                        cuenta = 0
                        sleep(2)
                        break
                    cuenta += 1
                pantalla1()
                cursor = 1
                lcd.set_cursor(15, 0)
                lcd.message(" ")
                curses.initscr()
                break

            if sentact == -1:
                motor.backward(speed)
                while True:
                    lcd.clear()
                    lcd.set_cursor(0, 0)
                    lcd.message("vueltas: " + caso)
                    lcd.set_cursor(0, 1)
                    lcd.message(str(cuenta))
                    GPIO.wait_for_edge(26, GPIO.FALLING)
                    print("Vuelta: " + str(cuenta))
                    if boton.is_pressed:
                        boton1()
                    if cuenta == vuelt:
                        motor.stop()
                        lcd.clear()
                        lcd.message("Fin de\nlas vueltas")
                        cuenta = 0
                        sleep(2)
                        break
                    cuenta += 1
                pantalla1()
                cursor = 1
                lcd.set_cursor(15, 0)
                lcd.message(" ")
                curses.initscr()
                break

    # Regreso
    if cursor == -3:
        cursor = 1
        pantalla1()
        lcd.set_cursor(15, 0)
        lcd.message("<")

# curses.wrapper(inicio)