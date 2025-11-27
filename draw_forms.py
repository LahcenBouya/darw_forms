from turtle import Turtle, Screen, done


my_screen = Screen()
my_screen.bgcolor("black")
my_screen.setup(width = 1000, height = 1000)


my_turtle = Turtle("turtle")
my_turtle.color("white")
my_turtle.pensize(3)
my_turtle.speed("fastest")

my_turtle.penup()

def draw_circles():
    my_turtle.penup()
    my_turtle.goto(-300, -300)
    my_turtle.pendown()
    for _ in range(10):
        my_turtle.left(360 / 10)
        my_turtle.circle(50)

def draw_squares():
    my_turtle.penup()
    my_turtle.goto(0, 0)
    my_turtle.pendown()
    for _ in range(10):
        for _ in range(4):
            my_turtle.forward(100)
            my_turtle.left(90)
        my_turtle.left(360/10)


def draw_triangles():
    my_turtle.penup()
    my_turtle.goto(300, 300)
    my_turtle.pendown()
    for _ in range(10):
        for _ in range(3):
            my_turtle.forward(100)
            my_turtle.left(120)
        my_turtle.left(360/10)


draw_circles()
draw_squares()
draw_triangles()

my_screen.mainloop()
