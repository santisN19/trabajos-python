import turtle

ventana = turtle.Screen()
ventana.title("Casita tortuguiñi")

t = turtle.Turtle()
t.color("white")
t.forward(300)
t.speed(0)

t.color("Brown")
t.forward(200)
t.left(90)
t.forward(200)
t.left(90)
t.forward(300)
t.left(90)
t.forward(200)
t.left(90)
t.forward(300)
t.left(90)
t.forward(200)

# techo
t.left(45)
t.forward(212)

t.left(90)
t.forward(212)

#pared-prta
t.left(45)
t.forward(200)

#puerta
t.left(90)
t.forward(125)

t.left(90)
t.forward(100)

t.right(90)
t.forward(50)

t.right(90)
t.forward(100)



#ventana-posicion


t.left(90)

t.forward(50)


t.left(90)
#ventana

t.color("white")
t.forward(125)
t.right(90)

t.color("brown")



for v in range(4):
    t.forward(50)
    t.right(90)


#ventana 2

t.left(180)
t.color("White")

t.forward(140)


t.color("blue")

for v in range(4):
    t.forward(50)
    t.left(90)


t.shape("turtle")

turtle.done()







