import turtle

ventana = turtle.Screen()
ventana.title("Laberinto")

t = turtle.Turtle()
t.speed(0)

t.color("white")
t.forward(300)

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


#laberinto posc
t.color("black")

t.up()

t.goto(-400,10)
t.down()

#laberinto 

t.left(180)

for v in range(2):
    t.forward(150)
    t.left(90)
    t.forward(50)
    t.left(90)


t.up()
t.goto(-200,10)
t.down()

for v in range(4):
    t.forward(50)
    t.left(90)

t.up()
t.goto(-100,10)
t.down()

for v in range(2):
    t.forward(150)
    t.left(90)
    t.forward(80)
    t.left(90)

t.up()
t.goto(-400,-30)
t.down()

for v in range(2):
    t.forward(450)
    t.right(90)
    t.forward(50)   
    t.right(90)

t.up()
t.goto(-400,130)
t.down()

for v in range(2):
    t.forward(250)
    t.left(90)
    t.forward(50)
    t.left(90)

t.up()
t.goto(-100, 130)
t.down() 

for v in range(2):
    t.forward(150)
    t.left(90)
    t.forward(170)
    t.left(90)

t.up()
t.goto(-400, 230)
t.down() 

for v in range(2):
    t.forward(90)
    t.left(90)
    t.forward(50)
    t.left(90)

t.up()
t.goto(-260,230)
t.down() 

for v in range(2):
    t.forward(110)
    t.left(90)
    t.forward(50)
    t.left(90)


#tortuga

t.up()
t.goto(-450,105)
t.down() 

t.color("green")
t.speed(4)
t.shape("turtle")



camino= int(input("Eliga un camino: 1, 2, 3: \n"))





if camino==1:
    t.forward(700)
if camino==2:
    t.left(80)
    t.forward(100)
    t.left(-80)
    t.forward(320)
    t.right(90)
    t.forward(90)
    t.left(90) 
    t.forward(350)

if camino==3:
    t.right(80)
    t.forward(120)
    t.right(-80)
    t.forward(530)
    t.left(80)
    t.forward(100)
    
else:
    print("Camino invalido, reinicie.")



turtle.done()