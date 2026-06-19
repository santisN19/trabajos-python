import turtle

t = turtle.Turtle()
t.speed(0)

t.fillcolor("black")


t.begin_fill()
for i in range(4):
    t.forward(100)
    t.right(90)


t.end_fill() 


t.up()
t.left(180)
t.forward(50)


t.down()


t.begin_fill()
t.color("Blue")

for i in range(4):
    t.forward(100)
    t.left(90)

t.end_fill() 

t.up()
t.goto(0,-150)
t.down()
t.left(180)


t.begin_fill()
t.color("pink")

for i in range(4):
    t.forward(100)
    t.right(90)

t.end_fill() 

turtle.done()