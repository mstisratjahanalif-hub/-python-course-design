import turtle
import math

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

screen = turtle.Screen()
screen.setup(800, 800)
screen.bgcolor("#cdeffd")
screen.title("SpongeBob")

YELLOW = "#ffe14d"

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
line([(-155, -35), (-235, -105)], 26, YELLOW)
line([(155, -35), (235, 45)], 26, YELLOW)

# Sleeves
circle(-160, -38, 34, "white")
circle(160, -38, 34, "white")

# Hands
circle(-248, -122, 34, YELLOW)
circle(248, 62, 34, YELLOW)
circle(-272, -100, 15, YELLOW)
circle(272, 85, 15, YELLOW)
circle(-255, -152, 15, YELLOW)
circle(255, 32, 15, YELLOW)

# Legs
line([(-70, -235), (-70, -320)], 30, YELLOW)
line([(70, -235), (70, -320)], 30, YELLOW)

# Socks
polygon([(-88, -285), (-52, -285), (-52, -325), (-88, -325)], "white")
polygon([(52, -285), (88, -285), (88, -325), (52, -325)], "white")
line([(-88, -298), (-52, -298)], 7, "red")
line([(52, -298), (88, -298)], 7, "red")
line([(-88, -312), (-52, -312)], 7, "#3a6ea5")
line([(52, -312), (88, -312)], 7, "#3a6ea5")

# Shoes
ellipse(-82, -345, 62, 26, 0, "black")
ellipse(82, -345, 62, 26, 0, "black")

# Body
polygon([(-165, 255), (165, 255), (165, -155), (-165, -155)], YELLOW)

# Sponge holes
for x, y, r in [(-125, 205, 20), (125, 215, 16), (-135, 55, 15),
                (138, 75, 20), (-118, -55, 13), (122, -45, 12),
                (95, 160, 11), (-100, 150, 10)]:
    ellipse(x, y, r, r * 0.75, 20, "#d9b92c")

# Shirt
polygon([(-165, -105), (165, -105), (165, -155), (-165, -155)], "white")

# Collar
polygon([(-55, -105), (0, -140), (-18, -105)], "white")
polygon([(55, -105), (0, -140), (18, -105)], "white")

# Tie
polygon([(-16, -112), (16, -112), (10, -140), (-10, -140)], "red")
polygon([(-10, -140), (10, -140), (20, -205), (0, -228), (-20, -205)], "red")

# Pants
polygon([(-165, -155), (165, -155), (165, -240), (-165, -240)], "#8a5a2b")

# Belt
for x in [-135, -82, -28, 28, 82, 135]:
    polygon([(x-20, -162), (x+20, -162), (x+20, -185), (x-20, -185)], "black")

# Eyes
ellipse(-52, 145, 52, 62, 0, "white")
ellipse(52, 145, 52, 62, 0, "white")
circle(-42, 140, 26, "#57b7e6")
circle(42, 140, 26, "#57b7e6")
circle(-42, 140, 13, "black")
circle(42, 140, 13, "black")
circle(-34, 150, 6, "white")
circle(50, 150, 6, "white")

# Eyelashes
line([(-82, 198), (-98, 222)], 5, "black")
line([(-52, 207), (-52, 235)], 5, "black")
line([(-22, 198), (-8, 222)], 5, "black")
line([(22, 198), (8, 222)], 5, "black")
line([(52, 207), (52, 235)], 5, "black")
line([(82, 198), (98, 222)], 5, "black")

# Long nose
ellipse(0, 82, 24, 52, 12, YELLOW)

# Cheeks
ellipse(-112, 42, 34, 24, 0, "#ffb3a0")
ellipse(112, 42, 34, 24, 0, "#ffb3a0")
for x in [-122, -105, 105, 122]:
    circle(x, 48, 4, "black")

# Big smile
t.penup()
t.goto(-105, 55)
t.pendown()
t.color("black")
t.pensize(5)
t.setheading(-55)
t.circle(112, 110)
t.setheading(0)

# Two big teeth
polygon([(-38, -18), (-2, -28), (-2, -72), (-34, -68)], "white")
polygon([(2, -28), (38, -18), (34, -68), (2, -72)], "white")

# Chin line
line([(-35, -82), (35, -82)], 3, "black")

# Name
t.penup()
t.goto(0, -392)
t.color("black")
t.write("SPONGEBOB", align="center", font=("Arial", 28, "bold"))

turtle.done()