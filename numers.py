from ssd1306 import SSD1306_I2C
import time

class Digit():
    def __init__(self, x, y):
        self._value = 0
        self._x = x							#	Координата x
        self._y = y							#	Координата y
        self._w = 10						#	Ширина
        self._h = 7							#	Высота
        self._oled = None

    # def update(self, value):
    #     self.write(False)
    #     self._value = value
    #     self.write()
    def update(self):
        self.write(False)
        self.write()

    def segment_A(self, on_display):
        self._oled.fill_rect(self._x, self._y, self._w, 3, on_display)

    def segment_B(self, on_display):
        self._oled.fill_rect(self._x + 10, self._y + 4, 3, self._h, on_display)

    def segment_C(self, on_display):
        self._oled.fill_rect(self._x + 10, self._y + 16, 3, self._h, on_display)

    def segment_D(self, on_display):
        self._oled.fill_rect(self._x, self._y + 24, self._w, 3, on_display)

    def segment_E(self, on_display):
        self._oled.fill_rect(self._x - 3, self._y + 16, 3, self._h, on_display)

    def segment_F(self, on_display):
        self._oled.fill_rect(self._x - 3, self._y + 4, 3, self._h, on_display)

    def segment_G(self, on_display):
        self._oled.fill_rect(self._x, self._y + 12, self._w, 3, on_display)

    def write(self, on_display = True):
        if self._value == 0:
            self.segment_A(on_display)
            self.segment_B(on_display)
            self.segment_C(on_display)
            self.segment_D(on_display)
            self.segment_E(on_display)
            self.segment_F(on_display)
        if self._value == 1:
            self.segment_B(on_display)
            self.segment_C(on_display)
        if self._value == 2:
            self.segment_A(on_display)
            self.segment_B(on_display)
            self.segment_D(on_display)
            self.segment_E(on_display)
            self.segment_G(on_display)
        if self._value == 3:
            self.segment_A(on_display)
            self.segment_B(on_display)
            self.segment_C(on_display)
            self.segment_D(on_display)
            self.segment_G(on_display)
        if self._value == 4:
            self.segment_B(on_display)
            self.segment_C(on_display)
            self.segment_G(on_display)
            self.segment_F(on_display)
        if self._value == 5:
            self.segment_A(on_display)
            self.segment_C(on_display)
            self.segment_D(on_display)
            self.segment_G(on_display)
            self.segment_F(on_display)
        if self._value == 6:
            self.segment_A(on_display)
            self.segment_G(on_display)
            self.segment_C(on_display)
            self.segment_D(on_display)
            self.segment_E(on_display)
            self.segment_F(on_display)
        if self._value == 7:
            self.segment_A(on_display)
            self.segment_B(on_display)
            self.segment_C(on_display)
        if self._value == 8:
            self.segment_A(on_display)
            self.segment_B(on_display)
            self.segment_C(on_display)
            self.segment_D(on_display)
            self.segment_E(on_display)
            self.segment_F(on_display)
            self.segment_G(on_display)
        if self._value == 9:
            self.segment_A(on_display)
            self.segment_B(on_display)
            self.segment_C(on_display)
            self.segment_D(on_display)
            self.segment_F(on_display)
            self.segment_G(on_display)
        self._oled.show()

class Points():
    def __init__(self, x, y):
        self._x = x
        self._y = y
        self._oled = None
        self._state = True

    def display(self):
        self._oled.fill_rect(self._x, self._y, 4, 4, self._state)
        self._oled.fill_rect(self._x, self._y + 12, 4, 4, self._state)
        self._oled.show()
