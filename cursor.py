import turtle

t = turtle.Turtle()
t.speed(3)
t.width(3)

# Function to draw polygon
def draw_shape(points, fill_color, outline="black"):
    t.color(outline, fill_color)
    t.begin_fill()
    t.penup()
    t.goto(points[0])
    t.pendown()
    for p in points[1:]:
        t.goto(p)
    t.goto(points[0])
    t.end_fill()

# Draw outer shield (red border)
outer_shield = [
    (-100, 100), (100, 100), (120, 60),
    (0, -120), (-120, 60)
]
draw_shape(outer_shield, "red")

# Draw inner shield (yellow)
inner_shield = [
    (-80, 80), (80, 80), (95, 55),
    (0, -100), (-95, 55)
]
draw_shape(inner_shield, "yellow")

# Draw a simple "S"
t.penup()
t.goto(-50, 30)
t.pendown()
t.color("red")
t.width(6)

t.goto(50, 30)
t.goto(30, 0)
t.goto(-30, 0)
t.goto(-50, -30)
t.goto(50, -30)

turtle.done()