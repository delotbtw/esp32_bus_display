import time

from display import ILI9341

tft = ILI9341()

# размеры
HEADER_H = 32
STOP_H = 96
STOP_TITLE_H = 24
ROW_H = 28

# цвета
BG_MAIN = tft.rgb565(0, 0, 0)
BG_HEADER = tft.rgb565(0, 90, 160)
BG_STOP = tft.rgb565(20, 20, 20)
BG_ROW = tft.rgb565(40, 40, 40)

TEXT_MAIN = tft.rgb565(255, 255, 255)
TEXT_MUTED = tft.rgb565(180, 180, 180)
TEXT_ALERT = tft.rgb565(255, 60, 60)

# кэш состояния
_last_data = {0: {}, 1: {}, 2: {}}
_last_minute = None


FONT_5x7 = {
    '0': [0x3E, 0x51, 0x49, 0x45, 0x3E],
    '1': [0x00, 0x42, 0x7F, 0x40, 0x00],
    '2': [0x42, 0x61, 0x51, 0x49, 0x46],
    '3': [0x21, 0x41, 0x45, 0x4B, 0x31],
    '4': [0x18, 0x14, 0x12, 0x7F, 0x10],
    '5': [0x27, 0x45, 0x45, 0x45, 0x39],
    '6': [0x3C, 0x4A, 0x49, 0x49, 0x30],
    '7': [0x01, 0x71, 0x09, 0x05, 0x03],
    '8': [0x36, 0x49, 0x49, 0x49, 0x36],
    '9': [0x06, 0x49, 0x49, 0x29, 0x1E],
    ':': [0x00, 0x36, 0x36, 0x00, 0x00],
    ' ': [0, 0, 0, 0, 0],
    'А': [0x7E, 0x11, 0x11, 0x11, 0x7E],
    'Б': [0x7F, 0x49, 0x49, 0x49, 0x31],
    'В': [0x7F, 0x49, 0x49, 0x49, 0x36],
    'Г': [0x7F, 0x01, 0x01, 0x01, 0x01],
    'Д': [0xE0, 0x51, 0x4F, 0x41, 0xFF],
    'Е': [0x7F, 0x49, 0x49, 0x49, 0x41],
    'И': [0x7F, 0x20, 0x10, 0x08, 0x7F],
    'К': [0x7F, 0x08, 0x14, 0x22, 0x41],
    'Л': [0x40, 0x3E, 0x01, 0x01, 0x7F],
    'М': [0x7F, 0x02, 0x0C, 0x02, 0x7F],
    'Н': [0x7F, 0x08, 0x08, 0x08, 0x7F],
    'О': [0x3E, 0x41, 0x41, 0x41, 0x3E],
    'П': [0x7F, 0x01, 0x01, 0x01, 0x7F],
    'Р': [0x7F, 0x09, 0x09, 0x09, 0x06],
    'С': [0x3E, 0x41, 0x41, 0x41, 0x22],
    'Т': [0x01, 0x01, 0x7F, 0x01, 0x01],
    'У': [0x47, 0x28, 0x10, 0x08, 0x07],
    'Х': [0x63, 0x14, 0x08, 0x14, 0x63],
    'Я': [0x46, 0x29, 0x19, 0x09, 0x7F],
    '.': [0x00, 0x60, 0x60, 0x00, 0x00],
    '(': [0x00, 0x1C, 0x22, 0x41, 0x00],
    ')': [0x00, 0x41, 0x22, 0x1C, 0x00],
    'Ы': [0x7F,0x20,0x10,0x08,0x7F],

}


# === текст ===

def text_width(text, scale):
    return len(text) * 6 * scale

def draw_text(x, y, text, color, scale=2, bold=False):
    cx = x
    for ch in text:
        glyph = FONT_5x7.get(ch)
        if not glyph:
            cx += 6 * scale
            continue

        for col in range(5):
            line = glyph[col]
            for row in range(7):
                if line & (1 << row):
                    tft.fill_rect(
                        cx + col * scale,
                        y + row * scale,
                        scale,
                        scale,
                        color
                    )
                    if bold:
                        tft.fill_rect(
                            cx + col * scale + 1,
                            y + row * scale,
                            scale,
                            scale,
                            color
                        )
        cx += 6 * scale

def draw_text_centered(y, text, color, scale=2, bold=False):
    max_width = 240
    tw = text_width(text, scale)

    if tw > max_width:
        text = text[: max_width // (6 * scale)]
        tw = text_width(text, scale)

    x = (240 - tw) // 2
    if x < 0:
        x = 0

    draw_text(x, y, text, color, scale, bold)

# === layout ===

def draw_layout():
    tft.fill_screen(BG_MAIN)
    tft.fill_rect(0, 0, 240, HEADER_H, BG_HEADER)

    for i in range(3):
        y = HEADER_H + i * STOP_H
        tft.fill_rect(0, y, 240, STOP_H, BG_STOP)
        tft.fill_rect(0, y, 240, STOP_TITLE_H, BG_ROW)

def draw_stop(index, title, _):
    y = HEADER_H + index * STOP_H
    title = title.upper()
    ty = y + (STOP_TITLE_H - 14) // 2
    draw_text_centered(ty, title, TEXT_MAIN, scale=2, bold=True)
    
def draw_no_data(index):
    y = HEADER_H + index * STOP_H + STOP_TITLE_H

    # очищаем область строк маршрутов
    tft.fill_rect(
        0,
        y,
        240,
        STOP_H - STOP_TITLE_H,
        BG_STOP
    )

    draw_text_centered(
        y + (STOP_H - STOP_TITLE_H) // 2 - 7,
        "НЕТ ДАННЫХ",
        TEXT_MUTED,
        scale=2,
        bold=True
    )


# === обновления ===

def update_route(index, row, route):
    y = HEADER_H + index * STOP_H + STOP_TITLE_H + row * ROW_H

    # очищаем левую часть строки
    tft.fill_rect(0, y, 120, ROW_H, BG_STOP)

    if route is None:
        return

    draw_text(12, y + 6, route, TEXT_MAIN, scale=2, bold=True)


def update_minutes(index, row, minutes):
    y = HEADER_H + index * STOP_H + STOP_TITLE_H + row * ROW_H
    tft.fill_rect(120, y, 120, ROW_H, BG_STOP)

    if not minutes:
        draw_text(140, y + 6, "--", TEXT_MUTED, scale=2)
        return

    right_padding = 10
    base_x = 240 - right_padding

    # второй автобус (блеклый, справа)
    second_width = 0
    if len(minutes) > 1:
        second_text = str(minutes[1])
        scale2 = 1
        tw2 = text_width(second_text, scale2)
        x2 = base_x - tw2

        draw_text(
            x2,
            y + 10,
            second_text,
            TEXT_MUTED,
            scale=scale2
        )

        second_width = tw2 + 6  # зазор между цифрами

    # первый автобус (жирный, левее)
    first_text = str(minutes[0])
    scale1 = 2
    tw1 = text_width(first_text, scale1)
    x1 = base_x - second_width - tw1

    color1 = TEXT_ALERT if minutes[0] <= 3 else TEXT_MAIN

    draw_text(
        x1,
        y + 4,
        first_text,
        color1,
        scale=scale1,
        bold=True
    )


def update_stop(index, routes):
    global _last_data

    if not routes:
        draw_no_data(index)
        _last_data[index] = {}
        return

    for row in range(2):
        if row < len(routes):
            route, minutes = routes[row]
        else:
            route, minutes = None, None

        prev = _last_data[index].get(route)

        if route not in _last_data[index]:
            update_route(index, row, route)

        if prev != minutes:
            update_minutes(index, row, minutes)

    _last_data[index] = {r: m for r, m in routes}



def update_clock():
    global _last_minute

    t = time.localtime()
    hh, mm = t[3], t[4]

    if mm == _last_minute:
        return

    _last_minute = mm

    # очищаем ВСЮ область часов с запасом
    tft.fill_rect(
        0,          # x
        0,          # y
        240,        # width
        HEADER_H,   # height
        BG_HEADER
    )

    # рисуем время заново, центрированно
    time_text = f"{hh:02d}:{mm:02d}"
    scale = 3
    tw = text_width(time_text, scale)
    x = (240 - tw) // 2
    y = (HEADER_H - 7 * scale) // 2

    draw_text(x, y, time_text, TEXT_MAIN, scale=scale, bold=True)

