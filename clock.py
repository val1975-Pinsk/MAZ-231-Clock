from machine import Pin, I2C, Timer
from ssd1306 import SSD1306_I2C
import framebuf
from numers import Digit, Points
import time
'''
        Длинное нажатие на кнопку энкодера включает режим устновки отображаемого времени.
    Короткое нажатие - переключение установки часов/минут, т.е.

'''
class Encoder(Pin):

    def __init__(self, sw_pin, dt_pin, clk_pin):
        self.timer = None
        self.sw = Pin(sw_pin, Pin.IN)
        self.sw_event_time = None
        self.sw.irq(handler = self.sw_low_handler, trigger = Pin.IRQ_FALLING)   #
        self.dt = Pin(dt_pin, Pin.IN)
        self.dt.irq(handler = self.dt_handler, trigger = Pin.IRQ_RISING)
        self.clk = Pin(clk_pin, Pin.IN)
        self.count = 0

    def sw_high_handler(self, pin):
        global clock
        time.sleep_ms(50)
        if time.ticks_ms() - self.sw_event_time > 500:
            if clock.mode & 1:
                clock.mode = 6
            else:
                clock.mode = 1
        else:
            if clock.mode & 2:
                if clock.mode & 4:
                    clock.mode = 2
                    clock.mode = clock.mode | 8
                else:
                    clock.mode = 2
                    clock.mode = clock.mode | 4
        self.sw.irq(handler = self.sw_low_handler, trigger = Pin.IRQ_FALLING)

    def sw_low_handler(self, pin):
        time.sleep_ms(50)
        self.sw_event_time = time.ticks_ms()
        self.sw.irq(handler = self.sw_high_handler, trigger = Pin.IRQ_RISING)

    def dt_timer_callback(self, timer):
        global clock
        clock.direct = None

    def dt_handler(self, pin):
        global clock
        if clock.setting_target != None:
            clock.second = 30
            clock.setting_target.increment()

class ClockDigits():
    def __init__(self, digit_1, digit_2, limit):
        self.value = 0
        self.limit = limit
        self.digit_1 = digit_1
        self.digit_2 = digit_2
        self.overflow = False

    def increment(self):
        self.value += 1
        if self.value > self.limit:
            self.value = 0
            self.overflow = True
        encoder.dt.irq(handler = None)
        self.clear()
        self.write()
        encoder.dt.irq(handler = encoder.dt_handler, trigger = Pin.IRQ_RISING)

    def write(self, on_display = True):
        self.digit_1._value = self.value // 10
        self.digit_1.write()
        self.digit_2._value = self.value - self.digit_1._value * 10
        self.digit_2.write()

    def update(self):
        self.digit_1.update()
        self.digit_2.update()

    def clear(self):
        self.digit_1.write(False)
        self.digit_2.write(False)

class Clock():
    def __init__(self, hour, minute, points):
        self.second_timer = Timer(mode = Timer.PERIODIC, period = 1000, callback = self.second_tick)
        self.second = 0
        self.direct = None
        self.hour = hour			    #	Значение количества часов.
        self.minute = minute			#	Значение количества минут.
        self.points = points
        self.mode = 1		    #	Режим:
#                                         0001 - режим хода часов;
#                                         0010 - режим установки отображаемого времени;
#                                         0110 - режим установки количества часов;
#                                         1010 - режим установки количества минут;

        self.setting_target = None

    def second_tick(self, timer):
        self.points._state = not self.points._state
        if self.mode & 2 and self.setting_target != None :
            if not self.points._state:
                self.setting_target.clear()
            else:
                self.setting_target.write()
            return
        self.points.display()

    def minute_set(self):
        self.setting_target = self.minute
        self.points._state = False
        self.setting_target.clear()
        while self.mode & 8:
            pass
        self.setting_target.write()

    def hour_set(self):
        self.setting_target = self.hour
        self.points._state = False
        self.setting_target.clear()
        while self.mode & 4:
            pass
        self.setting_target.write()

    def time_set(self):
        self.points._state = False
        self.points.display()
        while self.mode & 2:
            self.hour_set()
            self.minute_set()
        self.setting_target = None

    def run(self):
        last_points_state = self.points._state
        while self.mode & 1:
#           Режим хода часов.
#           -----------------
            while last_points_state == points._state:
                pass
            self.second += 1
            if self.second > 59:
                self.second = 0
                self.minute.increment()
                if self.minute.overflow:
                    self.minute.overflow = False
                    self.hour.increment()
                    self.hour.overflow = False
            last_points_state = points._state

sw_pin = 28
dt_pin = 27
clk_pin = 26
encoder = Encoder(sw_pin, dt_pin, clk_pin)
encoder.timer = Timer()

WIDTH  = 128                                            # oled display width
HEIGHT = 32                                             # oled display height
i2c = I2C(0, scl=Pin(21), sda=Pin(20), freq=200000)       # Init I2C using pins GP8 & GP9 (default I2C0 pins)
print("I2C Address      : "+hex(i2c.scan()[0]).upper()) # Display device address
print("I2C Configuration: "+str(i2c))                   # Display I2C config
oled = SSD1306_I2C(WIDTH, HEIGHT, i2c)					# Init oled display

digit_1 = Digit(21, 5)
digit_1._oled = oled

digit_2 = Digit(44, 5)
digit_2._oled = oled

hour = ClockDigits(digit_1, digit_2, 23)

digit_3 = Digit(78, 5)
digit_3._oled = oled

digit_4 = Digit(101, 5)
digit_4._oled = oled

minute = ClockDigits(digit_3, digit_4, 59)

points = Points(64, 9)
points._oled = oled

clock = Clock(hour, minute, points)
hour.write()
minute.write()

try:
    while True:
        clock.run()
        clock.time_set()
except:
    pass
