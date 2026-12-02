import turtle
import math
import random

# Bildschirm einrichten
screen = turtle.Screen()
screen.setup(width=950, height=750)
screen.bgcolor("#070709")
screen.title("Schnelles Schlangenskelett mit Loopings in Python Turtle")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

# Parameter für hohe Geschwindigkeit und flüssige Optik
NUM_VERTEBRAE = 155
SEGMENT_SPACING = 6.0
MOVE_SPEED = 11.0  # Doppelt so schnell vorwärts

# Startposition und Bewegungsrichtung
head_x, head_y = 0.0, 0.0
heading = random.uniform(0, 2 * math.pi)
turn_rate = 0.0
target_turn = 0.0
angle_accumulated = 0.0
target_loop_angle = 0.0
loop_direction = 1

# Wirbel-Liste (von Kopf bis Schwanz initialisieren)
vertebrae = []
for i in range(NUM_VERTEBRAE):
    vx = head_x - math.cos(heading) * (i * SEGMENT_SPACING)
    vy = head_y - math.sin(heading) * (i * SEGMENT_SPACING)
    vertebrae.append([vx, vy])

def start_new_loop():
    """Plant den nächsten kleinen oder großen Looping (an höhere Speed angepasst)."""
    global target_turn, angle_accumulated, target_loop_angle, loop_direction

    angle_accumulated = 0.0
    if random.random() < 0.78:
        loop_direction *= -1

    loop_type = random.choice(["klein", "mittel", "gross"])

    if loop_type == "klein":
        target_turn = loop_direction * random.uniform(0.20, 0.26)
        target_loop_angle = random.uniform(6.0, 8.5)
    elif loop_type == "mittel":
        target_turn = loop_direction * random.uniform(0.14, 0.19)
        target_loop_angle = random.uniform(5.8, 6.8)
    else:
        target_turn = loop_direction * random.uniform(0.08, 0.13)
        target_loop_angle = random.uniform(5.5, 6.6)

start_new_loop()

def update_snake_path():
    """Führt den Kopf schnell durch die Loopings und zieht alle Wirbel nach."""
    global head_x, head_y, heading, turn_rate, angle_accumulated

    turn_rate += (target_turn - turn_rate) * 0.22

    # Sanftes Umlenken am Bildschirmrand
    margin_x, margin_y = 330, 240
    if abs(head_x) > margin_x or abs(head_y) > margin_y:
        angle_to_center = math.atan2(-head_y, -head_x)
        diff = (angle_to_center - heading + math.pi) % (2 * math.pi) - math.pi
        turn_rate += diff * 0.065

    heading += turn_rate
    angle_accumulated += abs(turn_rate)

    if angle_accumulated >= target_loop_angle:
        start_new_loop()

    head_x += math.cos(heading) * MOVE_SPEED
    head_y += math.sin(heading) * MOVE_SPEED

    vertebrae[0] = [head_x, head_y]

    for i in range(1, NUM_VERTEBRAE):
        prev_x, prev_y = vertebrae[i - 1]
        curr_x, curr_y = vertebrae[i]
        dx = prev_x - curr_x
        dy = prev_y - curr_y
        dist = math.hypot(dx, dy)
        if dist > 0:
            vertebrae[i][0] = prev_x - (dx / dist) * SEGMENT_SPACING
            vertebrae[i][1] = prev_y - (dy / dist) * SEGMENT_SPACING

def draw_rib_pair(x, y, angle, scale):
    """Zeichnet ein langes, geschwungenes Rippenpaar links und rechts."""
    if scale < 0.12:
        return

    rib_len = 35 * scale
    t.pensize(max(1.0, 2.1 * scale))
    t.pencolor("#CFC9BC")

    for side in (-1, 1):
        t.penup()
        t.goto(x, y)
        t.pendown()

        cur_x, cur_y = x, y
        for step in range(1, 5):
            bend = angle + side * (math.pi / 2.15) - (side * step * 0.21)
            step_len = rib_len / 4
            cur_x += math.cos(bend) * step_len
            cur_y += math.sin(bend) * step_len
            t.goto(cur_x, cur_y)

def draw_snake_skull(x, y, angle, tick):
    """Zeichnet den Schädel mit geöffnetem Kiefer und Fangzähnen."""
    cos_a = math.cos(angle)
    sin_a = math.sin(angle)

    def rot(px, py):
        return (x + px * cos_a - py * sin_a, y + px * sin_a + py * cos_a)

    jaw_open = 0.25 + abs(math.sin(tick * 0.2)) * 0.22

    # Unterkiefer
    t.pensize(3.2)
    t.pencolor("#C7C0B0")
    jaw_start = rot(-4, -3)
    jaw_tip = (
        jaw_start[0] + math.cos(angle - jaw_open) * 35,
        jaw_start[1] + math.sin(angle - jaw_open) * 35
    )
    t.penup()
    t.goto(jaw_start)
    t.pendown()
    t.goto(jaw_tip)

    # Kleine Zähne am Unterkiefer
    t.pensize(1.3)
    for i in range(1, 5):
        frac = i / 5
        zx = jaw_start[0] + (jaw_tip[0] - jaw_start[0]) * frac
        zy = jaw_start[1] + (jaw_tip[1] - jaw_start[1]) * frac
        t.penup()
        t.goto(zx, zy)
        t.pendown()
        t.goto(
            zx + math.cos(angle - jaw_open + 1.3) * 4.5,
            zy + math.sin(angle - jaw_open + 1.3) * 4.5
        )

    # Oberkopf
    skull_pts = [
        rot(-8, 6), rot(12, 11), rot(34, 4),
        rot(36, -1), rot(14, -4), rot(-8, 2)
    ]
    t.penup()
    t.goto(skull_pts[0])
    t.fillcolor("#EFECE4")
    t.pencolor("#EFECE4")
    t.begin_fill()
    for pt in skull_pts[1:]:
        t.goto(pt)
    t.goto(skull_pts[0])
    t.end_fill()

    # Giftzähne
    t.pensize(2.4)
    t.pencolor("#FFFFFF")
    for offset in (26, 31):
        fang_base = rot(offset, -1)
        fang_tip = rot(offset - 3, -12)
        t.penup()
        t.goto(fang_base)
        t.pendown()
        t.goto(fang_tip)

    # Augenhöhle
    eye_pos = rot(16, 2)
    t.penup()
    t.goto(eye_pos[0], eye_pos[1] - 4)
    t.fillcolor("#070709")
    t.begin_fill()
    t.circle(4.2)
    t.end_fill()

def draw_scene(tick):
    t.clear()

    # 1. Rippen vom Schwanz bis zum Kopf zeichnen
    for i in range(NUM_VERTEBRAE - 3, 2, -1):
        progress = i / NUM_VERTEBRAE
        if progress < 0.08:
            taper = 0.45 + (progress / 0.08) * 0.55
        else:
            taper = max(0.0, 1.0 - ((progress - 0.08) / 0.86) ** 1.3)

        dx = vertebrae[i - 1][0] - vertebrae[i + 1][0]
        dy = vertebrae[i - 1][1] - vertebrae[i + 1][1]
        angle = math.atan2(dy, dx)
        draw_rib_pair(vertebrae[i][0], vertebrae[i][1], angle, taper)

    # 2. Wirbelsäule darüberlegen
    for i in range(NUM_VERTEBRAE - 1, -1, -1):
        progress = i / NUM_VERTEBRAE
        taper = max(0.22, 1.0 - progress * 0.78)
        px, py = vertebrae[i]

        if i > 0:
            t.pensize(4.8 * taper)
            t.pencolor("#E6E0D3")
            t.penup()
            t.goto(px, py)
            t.pendown()
            t.goto(vertebrae[i - 1])

        t.penup()
        t.goto(px, py - 3.2 * taper)
        t.fillcolor("#F7F4EC")
        t.begin_fill()
        t.circle(3.2 * taper)
        t.end_fill()

    # 3. Schädel ganz oben aufsetzen
    head_dx = vertebrae[0][0] - vertebrae[2][0]
    head_dy = vertebrae[0][1] - vertebrae[2][1]
    head_angle = math.atan2(head_dy, head_dx)
    draw_snake_skull(vertebrae[0][0], vertebrae[0][1], head_angle, tick)

# Hauptschleife ohne künstliche Verzögerung
tick = 0
try:
    while True:
        update_snake_path()
        draw_scene(tick)
        screen.update()
        tick += 1
except turtle.Terminator:
    pass
