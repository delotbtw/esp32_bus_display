from machine import Pin, SPI
import time

class ILI9341:
    def __init__(
        self,
        spi_id=2,
        baudrate=10_000_000,
        sck=18,
        mosi=23,
        cs=5,
        dc=16,
        rst=17,
        width=240,
        height=320
    ):
        self.width = width
        self.height = height

        self.spi = SPI(
            spi_id,
            baudrate=baudrate,
            polarity=0,
            phase=0,
            sck=Pin(sck),
            mosi=Pin(mosi)
        )

        self.cs = Pin(cs, Pin.OUT)
        self.dc = Pin(dc, Pin.OUT)
        self.rst = Pin(rst, Pin.OUT)

        self.cs.value(1)
        self.dc.value(1)

        self.reset()
        self.init()

    def reset(self):
        self.rst.value(0)
        time.sleep_ms(50)
        self.rst.value(1)
        time.sleep_ms(120)

    def cmd(self, c):
        self.cs.value(0)
        self.dc.value(0)
        self.spi.write(bytes([c]))
        self.cs.value(1)

    def data(self, d):
        self.cs.value(0)
        self.dc.value(1)
        self.spi.write(d)
        self.cs.value(1)

    def init(self):
        self.cmd(0x01)
        time.sleep_ms(100)

        self.cmd(0x11)
        time.sleep_ms(120)

        self.cmd(0x36)
        self.data(b'\x48')

        self.cmd(0x3A)
        self.data(b'\x55')

        self.cmd(0xB1)
        self.data(b'\x00\x18')

        self.cmd(0xB6)
        self.data(b'\x08\x82\x27')

        self.cmd(0xC0)
        self.data(b'\x23')

        self.cmd(0xC1)
        self.data(b'\x10')

        self.cmd(0xC5)
        self.data(b'\x3E\x28')

        self.cmd(0xC7)
        self.data(b'\x86')

        self.cmd(0x29)
        time.sleep_ms(50)

    def set_window(self, x0, y0, x1, y1):
        self.cmd(0x2A)
        self.data(bytes([
            x0 >> 8, x0 & 0xFF,
            x1 >> 8, x1 & 0xFF
        ]))

        self.cmd(0x2B)
        self.data(bytes([
            y0 >> 8, y0 & 0xFF,
            y1 >> 8, y1 & 0xFF
        ]))

        self.cmd(0x2C)

    def rgb565(self, r, g, b):
        return ((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3)

    def pixel(self, x, y, color):
        self.set_window(x, y, x, y)
        self.data(bytes([color >> 8, color & 0xFF]))

    def fill_rect(self, x, y, w, h, color):
        self.set_window(x, y, x + w - 1, y + h - 1)

        hi = color >> 8
        lo = color & 0xFF

        line = bytearray(w * 2)
        for i in range(w):
            line[2 * i] = hi
            line[2 * i + 1] = lo

        for _ in range(h):
            self.data(line)



    def fill_screen(self, color):
        self.fill_rect(0, 0, self.width, self.height, color)

