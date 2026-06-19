import turtle

ventana = turtle.Screen()
ventana.title("Pentágono con estrella centrada")

t = turtle.Turtle()
t.shape("turtle")

t.color("green")
for i in range(5):
    t.forward(100)
    t.left(72)

t.color("orange")
t.left(36)

for i in range(5):

    t.forward(160)
    t.left(144)
  

turtle.done()