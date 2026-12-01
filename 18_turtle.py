import turtle

t = turtle.Turtle()
t.pensize(5)
for i in range(90, 105):
    t.left(i)
    t.forward(i)
    t.right(i)
    t.goto(100, 50)
    t.forward(i-50)
    t.home()

    # t.pendown()
    t.right(i)
    t.forward(i)
    # t.penup()
    # t.speed(1)


turtle.done()