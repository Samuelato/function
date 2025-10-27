import turtle
pen=turtle.Turtle()
paper=turtle.Screen()

def city(size,sizze,angle,x,y,color):
    pen.up()
    pen.goto(x,y)
    pen.down()
    pen.fillcolor(color)
    pen.begin_fill()

    for i in range(2):
        pen.forward(size)
        pen.left(angle)
        pen.forward(sizze)
        pen.left(angle)
    pen.end_fill()



city(200,400,90,-300,-260,"grey")
city(120,240,90,-100,-260,"Black")

turtle.done()