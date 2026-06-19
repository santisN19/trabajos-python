import turtle

ventana = turtle.Screen()
ventana.title("Cono de helado")

t = turtle.Turtle()
t.shape("turtle")
t.speed(0)

#triangulo

t.begin_fill()

t.color("wheat")


t.forward(100)

for i in range(2):
    t.right(120)
    t.forward(150)


t.right(120)
t.forward(150)

t.end_fill()


t.color("white")
t.left(90)
t.forward(80)

#circulo

t.begin_fill()
t.color("cyan")
t.circle(80)
t.end_fill()


turtle.done()
