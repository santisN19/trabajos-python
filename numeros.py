import turtle

ventana = turtle.Screen()
ventana.title("Numeros")

t = turtle.Turtle()
t.shape("turtle")
t.speed(0)

#numero 5
t.circle(90,180)

t.right(90)
t.forward(70)

t.right(90)
t.forward(70)

#numero 6

t.color("white")
t.goto(210, 10)


t.color("black")
t.circle(120,-180) 

#panza
t.color("white")
t.goto(210, 10)
t.color("black")
t.right(150)
t.circle(70,240) 

#numero 8
t.color("White")
t.goto(330, 10)

t.color("Black")


t.right(90)

t.circle(-65)

t.color("white")
t.goto(330, 138)

t.color("black")
t.circle(-60)

turtle.done()
