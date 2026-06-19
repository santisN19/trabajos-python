import turtle

ventana = turtle.Screen()

t = turtle.Turtle()
t.speed(0)

t.penup()
t.goto(-80, 350)  # Arriba y centrado
t.pendown()

# H
t.left(90)
t.forward(50)
t.backward(25)
t.right(90)
t.forward(20)
t.left(90)
t.forward(25)
t.backward(50)

# Espacio
t.penup()
t.right(90)
t.forward(30)
t.left(90)
t.pendown()

# O
for i in range(2):
    t.forward(50)
    t.right(90)
    t.forward(30)
    t.right(90)

#espacio

t.right(90)
t.forward(30)
t.up()
t.forward(30)
t.down()


#L

t.left(90)
t.forward(50)
t.left(180)
t.forward(50)
t.left(90)
t.forward(30)

#espacio



t.up()
t.forward(20)
t.down()


#a

t.left(80)
t.forward(50)
t.left(-80)
t.right(80)
t.forward(50)


t.right(180)
t.forward(28)
t.left(70)
t.forward(10)



t.up()
t.goto(0,0)


turtle.done()