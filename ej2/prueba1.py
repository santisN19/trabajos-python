import turtle

pantalla = turtle.Screen()
pantalla.title("Mover con flechas")

t = turtle.Turtle()
t.speed(0)

def arriba():
    t.setheading(90)
    t.forward(20)

def abajo():
    t.setheading(270)
    t.forward(20)

def izquierda():
    t.setheading(180)
    t.forward(20)

def derecha():
    t.setheading(0)
    t.forward(20)


def levantar():
    t.up()

def agachar():
    t.down()

pantalla.listen()

pantalla.onkey(arriba, "Up")
pantalla.onkey(abajo, "Down")
pantalla.onkey(izquierda, "Left")
pantalla.onkey(derecha, "Right")
pantalla.onkey(levantar, "Shift_L")
pantalla.onkey(agachar, "Control_L")

pantalla.mainloop()