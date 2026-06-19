import turtle

t = turtle.Turtle()
t.speed(0)

def dibujacuadro(x,y, color):
    
    
    t.fillcolor(color)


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
    t.color(color)

    for i in range(4):
        t.forward(100)
        t.left(90)

    t.end_fill() 

    t.up()
    t.goto(0,-150)
    t.down()
    t.left(180)


    t.begin_fill()
    t.color(color)          

    for i in range(4):
        t.forward(100)
        t.right(90)

    t.end_fill() 
    t.up()
    t.goto(x,y)
    t.down()
dibujacuadro(300,120, "blue")
dibujacuadro(-300,-300, "pink")
dibujacuadro(100,200, "green")

turtle.done()

    