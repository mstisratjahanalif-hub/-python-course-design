import turtle
import math

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

screen = turtle.Screen()
screen.setup(800, 800)
screen.bgcolor("white")
screen.title("Tom")

GRAY = "#8a95a5"
DARK = "black"

def ellipse(x, y, rx, ry, angle, color):
    t.penup()
    pts = []
    for i in range(73):
        a = math.radians(i * 5)
        px = rx * math.cos(a)
        py = ry * math.sin(a)
        r = math.radians(angle)
        pts.append((x + px*math.cos(r) - py*math.sin(r),
                    y + px*math.sin(r) + py*math.cos(r)))
    t.goto(pts[0])
    t.pendown()
    t.color(DARK, color)
    t.pensize(3)
    t.begin_fill()
    for p in pts:
        t.goto(p)
    t.end_fill()

def polygon(points, color):
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.color(DARK, color)
    t.pensize(3)
    t.begin_fill()
    for p in points[1:]:
        t.goto(p)
    t.goto(points[0])
    t.end_fill()

def line(points, width, color):
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.color(color)
    t.pensize(width)
    for p in points[1:]:
        t.goto(p)
    t.pensize(1)

# Tail
line([(-90, -180), (-210, -160), (-260, -60), (-230, 30)], 34, GRAY)
line([(-90, -180), (-210, -160), (-260, -60), (-230, 30)], 3, DARK)
ellipse(-230, 45, 24, 34, 20, "white")

# Feet
ellipse(-85, -345, 82, 24, 0, "white")
ellipse(105, -345, 82, 24, 0, "white")

# Legs
line([(-55, -235), (-65, -325)], 42, GRAY)
line([(70, -235), (85, -325)], 42, GRAY)

# Body
ellipse(0, -95, 135, 185, 0, GRAY)

# Belly
ellipse(0, -130, 88, 135, 0, "white")

# Left arm
line([(-105, 15), (-205, -55), (-225, -145)], 34, GRAY)
ellipse(-228, -175, 42, 36, 0, "white")
ellipse(-262, -150, 18, 30, 35, "white")
ellipse(-232, -205, 18, 30, 0, "white")
ellipse(-195, -198, 18, 30, -35, "white")

# Right arm up (waving)
line([(105, 25), (205, 95), (235, 185)], 34, GRAY)
ellipse(242, 220, 44, 40, 0, "white")
ellipse(205, 255, 17, 36, 30, "white")
ellipse(242, 268, 17, 38, 0, "white")
ellipse(278, 252, 17, 36, -30, "white")
ellipse(282, 205, 28, 17, -35, "white")

# Ears
polygon([(-125, 245), (-155, 365), (-45, 300)], GRAY)
polygon([(125, 245), (155, 365), (45, 300)], GRAY)
polygon([(-118, 270), (-132, 335), (-70, 295)], "pink")
polygon([(118, 270), (132, 335), (70, 295)], "pink")

# Head
ellipse(0, 185, 155, 125, 0, GRAY)

# Hair
polygon([(-25, 300), (0, 355), (18, 302)], GRAY)
polygon([(5, 302), (45, 345), (42, 295)], GRAY)

# Muzzle
ellipse(0, 118, 92, 58, 0, "white")

# Eyes
ellipse(-48, 218, 36, 50, 0, "white")
ellipse(48, 218, 36, 50, 0, "white")
ellipse(-42, 212, 18, 32, 0, "#7ac74f")
ellipse(42, 212, 18, 32, 0, "#7ac74f")
ellipse(-40, 208, 9, 18, 0, "black")
ellipse(40, 208, 9, 18, 0, "black")
ellipse(-36, 218, 4, 6, 0, "white")
ellipse(44, 218, 4, 6, 0, "white")

# Eyebrows
line([(-82, 272), (-35, 285)], 6, DARK)
line([(82, 272), (35, 285)], 6, DARK)

# Nose
ellipse(0, 155, 30, 19, 0, "#e56b8c")
ellipse(-9, 162, 10, 5, 20, "#ffb3c6")

# Mouth
t.penup()
t.goto(-58, 105)
t.pendown()
t.color(DARK)
t.pensize(4)
t.setheading(-55)
t.circle(62, 110)
t.setheading(0)

# Tongue
ellipse(18, 72, 34, 16, -8, "#f48fb1")

# Whiskers
for y, dy in [(145, 18), (125, 0), (105, -18)]:
    line([(-75, y), (-195, y + dy)], 3, DARK)
    line([(75, y), (195, y + dy)], 3, DARK)

# Name
t.penup()
t.goto(0, -392)
t.color("black")
t.write("TOM", align="center", font=("Arial", 28, "bold"))

turtle.done()