import turtle
import math

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

screen = turtle.Screen()
screen.setup(800, 800)
screen.bgcolor("white")
screen.title("Minion")

YELLOW = "#ffd93b"
BLUE = "#3a6ea5"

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
    t.color("black", color)
    t.pensize(3)
    t.begin_fill()
    for p in pts:
        t.goto(p)
    t.end_fill()

def circle(x, y, r, color):
    ellipse(x, y, r, r, 0, color)

def polygon(points, color):
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.color("black", color)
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

# Arms
line([(-125, -40), (-205, -130)], 34, YELLOW)
line([(125, -40), (205, -130)], 34, YELLOW)

# Black gloves
circle(-218, -155, 42, "black")
circle(218, -155, 42, "black")
circle(-252, -125, 18, "black")
circle(252, -125, 18, "black")
circle(-228, -195, 18, "black")
circle(228, -195, 18, "black")

# Shoes
ellipse(-72, -345, 72, 28, 0, "black")
ellipse(72, -345, 72, 28, 0, "black")

# Legs
polygon([(-95, -260), (-45, -260), (-45, -330), (-95, -330)], BLUE)
polygon([(45, -260), (95, -260), (95, -330), (45, -330)], BLUE)

# Body (capsule shape)
ellipse(0, 20, 150, 255, 0, YELLOW)

# Hair
line([(0, 272), (-8, 345)], 5, "black")
line([(-28, 265), (-62, 330)], 5, "black")
line([(28, 265), (62, 330)], 5, "black")
line([(-52, 250), (-105, 300)], 5, "black")
line([(52, 250), (105, 300)], 5, "black")

# Overalls bottom
polygon([(-142, -85), (142, -85), (128, -235),
         (45, -275), (-45, -275), (-128, -235)], BLUE)

# Overalls front
polygon([(-82, -85), (82, -85), (82, -190), (-82, -190)], BLUE)

# Straps
polygon([(-145, 35), (-82, -85), (-52, -85), (-118, 55)], BLUE)
polygon([(145, 35), (82, -85), (52, -85), (118, 55)], BLUE)

# Buttons
circle(-68, -98, 13, "black")
circle(68, -98, 13, "black")

# Pocket
polygon([(-42, -165), (42, -165), (30, -225), (-30, -225)], "#2f5d8a")
line([(-42, -165), (42, -165)], 3, "black")

# Goggle strap
polygon([(-150, 155), (150, 155), (150, 118), (-150, 118)], "black")

# Goggles (two eyes)
circle(-58, 138, 62, "#b8c0c8")
circle(58, 138, 62, "#b8c0c8")
circle(-58, 138, 48, "white")
circle(58, 138, 48, "white")

# Eyes
circle(-50, 138, 24, "#7a4a21")
circle(50, 138, 24, "#7a4a21")
circle(-50, 138, 12, "black")
circle(50, 138, 12, "black")
circle(-42, 148, 6, "white")
circle(58, 148, 6, "white")

# Smile
t.penup()
t.goto(-62, 28)
t.pendown()
t.color("black")
t.pensize(5)
t.setheading(-58)
t.circle(68, 116)
t.setheading(0)

# Teeth
polygon([(-28, 2), (28, 2), (22, -24), (-22, -24)], "white")
line([(0, 2), (0, -24)], 3, "black")

# Cheeks
ellipse(-105, 45, 24, 14, 0, "#ffb3a0")
ellipse(105, 45, 24, 14, 0, "#ffb3a0")

# Name
t.penup()
t.goto(0, -392)
t.color("black")
t.write("MINION", align="center", font=("Arial", 28, "bold"))

turtle.done()