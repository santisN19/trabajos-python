import turtle
import math

# Escalera
t = turtle.Turtle()
t.speed(0)

t.up()
t.goto(-480, -395)
t.down()

for i in range(20):
    t.forward(85)
    t.left(90)
    t.forward(70)
    t.right(90)

# Tortuga que salta
rana = turtle.Turtle()
rana.shape("turtle")
rana.color("green")
rana.speed(0)

x = -480
y = -395

rana.up()
rana.goto(x, y)
rana.down()

# Saltar 10 escalones
for escalon in range(11):

    for paso in range(85):

        altura = math.sin(paso * 3.14 / 85) * 40

        rana.goto(
            x + paso,
            y + paso * 70 / 85 + altura 
        )



    x = x + 85
    y = y + 70

turtle.done()   