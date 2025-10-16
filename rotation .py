import turtle
import math
import time
import winsound  # For the beat sound on Windows

# --- Screen setup ---
screen = turtle.Screen()
screen.setup(width=1000, height=800)
screen.bgcolor("#020819")
screen.title("🌞 Earth Orbit with Seasons & Beats (10s revolution)")
screen.tracer(0)

# --- Sun setup ---
sun = turtle.Turtle()
sun.shape("circle")
sun.color("#ffcc33")
sun.shapesize(4)
sun.penup()

# --- Glow effect ---
glow = turtle.Turtle()
glow.hideturtle()
glow.penup()
glow.color("#ffb347")
for r in range(80, 160, 15):
    glow.goto(0, -r / 2)
    glow.pensize(2)
    glow.pendown()
    glow.circle(r / 2)
    glow.penup()

# --- Orbit path ---
radius = 300
orbit = turtle.Turtle()
orbit.hideturtle()
orbit.pencolor("#cfd9df")
orbit.pensize(1)
orbit.penup()
orbit.goto(0, -radius)
orbit.pendown()
orbit.circle(radius)
orbit.penup()

# --- Earth ---
earth = turtle.Turtle()
earth.shape("circle")
earth.color("#3ec1d3")
earth.shapesize(1.4)
earth.penup()

# --- Labels for seasons ---
label = turtle.Turtle()
label.hideturtle()
label.color("#e6e6e6")
label.penup()
font_style = ("Arial", 14, "bold")

# Seasons (cardinal points)
label.goto(0, radius + 30)
label.write("☀️ Summer (June)", align="center", font=font_style)

label.goto(0, -radius - 50)
label.write("❄️ Winter (December)", align="center", font=font_style)

label.goto(-radius - 80, 0)
label.write("🌸 Spring (March)", align="center", font=font_style)

label.goto(radius + 80, 0)
label.write("🍂 Autumn (September)", align="center", font=font_style)

# --- Earth–Sun distance ---
dist_label = turtle.Turtle()
dist_label.hideturtle()
dist_label.color("#aaaaaa")
dist_label.penup()
dist_label.goto(0, -370)
dist_label.write("🌎 Earth–Sun distance ≈ 149.6 million km",
                 align="center", font=("Arial", 13, "italic"))

# --- Trail setup ---
trail = turtle.Turtle()
trail.hideturtle()
trail.penup()
trail.pencolor("#2e8bc0")
trail.pensize(2)

# --- Motion setup ---
revolution_time = 10  # seconds per orbit
fps = 60
angle_step = 360 / (revolution_time * fps)
angle = 0

# --- Season detection angles ---
seasons = {
    "Spring": 180,   # left
    "Summer": 90,    # top
    "Autumn": 0,     # right
    "Winter": 270    # bottom
}
last_trigger = None

# --- Animation loop ---
while True:
    angle = (angle + angle_step) % 360
    rad = math.radians(angle)
    x = radius * math.cos(rad)
    y = radius * math.sin(rad)

    earth.goto(x, y)
    trail.goto(x, y)
    trail.dot(3, "#2e8bc0")

    # Color pulse
    brightness = (math.sin(math.radians(angle * 2)) + 1) / 2
    r, g, b = 0.2 + 0.4 * brightness, 0.7 + 0.2 * brightness, 1
    earth.color((r, g, b))

    # --- Trigger a beat when crossing each season ---
    for season, season_angle in seasons.items():
        # Small tolerance range so the event triggers once per crossing
        if abs(angle - season_angle) < 1.5:
            if last_trigger != season:
                winsound.Beep(800, 150)  # frequency, duration(ms)
                print(f"🎵 {season} reached!")
                last_trigger = season

    screen.update()
    time.sleep(1 / fps)
