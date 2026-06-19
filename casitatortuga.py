import turtle

ventana = turtle.Screen()
ventana.title("Casita tortuguiñi")

t = turtle.Turtle()
t.color("white")
t.forward(300)
t.speed(0)

#casa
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
t.color("purple")

t.left(45)
t.forward(212)

t.left(90)
t.forward(212)

t.color("Brown")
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

t.color("blue")



for v in range(4):
    t.forward(50)
    t.right(90)


#ventana 2

t.left(180)
t.color("White")

t.forward(150)


t.color("blue")

for v in range(4):
    t.forward(50)
    t.left(90)



#bajar

t.forward(50)

t.color("white")


t.forward(24)

t.color("brown")

t.forward(1)

t.color("white")
t.forward(1)


t.left(90)
#bajariz
t.forward(125)


t.right(90)


#piso
t.color("grey")

t.forward(175)


#buzon
t.right(90)
t.color("black")
t.forward(50)

t.left(90)



t.color("orange")
t.forward(30)
t.right(90)
t.forward(30)
t.right(90)
t.forward(60)
t.right(90)
t.forward(30)

t.left(180)
t.forward(30)

t.left(90)
t.forward(5)
t.color("red")
t.right(90)
t.forward(20)
t.right(180)
t.forward(20)



t.color("orange")

t.left(90)
t.forward(5)
t.right(90)
t.forward(30)

t.right(90)
t.forward(30)



t.color("black")

t.left(90)
t.forward(50)


t.color("grey")
t.right (90)
t.forward(100)




t.speed(1)
#caminar

t.color("white")
t.forward(300)

t.shape("turtle")


t.color("green")
t.right (180)
t.forward(875)













turtle.done()

