import turtle

pen=turtle.Turtle()
paper=turtle.Screen()

paper.bgcolor("black")
pen.color("green")
pen.speed(100)

def triangle(sides,angle,x,y):
    pen.up()
    pen.goto(x,y)
    pen.down()
    pen.fillcolor("green")
    pen.begin_fill()
    for i in range(3):
        pen.forward(sides)
        pen.left(angle)
    pen.end_fill()

triangle(120,120,0,100)
triangle(70,120,20,50)
triangle(40,120,40,25)


def rectangle(width,length,x,y):
    pen.up()
    pen.goto(x,y)
    pen.down()
    pen.fillcolor("brown")
    pen.begin_fill()
    for i in range(4):
        pen.forward(width)
        pen.left(length)
    pen.end_fill()

rectangle(20,90,50,5)


turtle.done()



# def greet(name):
#     print("hello, ,how are you?"+name)
# greet("Samuel")
# greet("Jhon")



# def code(number1,number2):
#     result=number1-number2
#     print("hello:"+str(result))
# code(12,9)


# def area(lengt,width):
#     awnser=lengt*width
#     print("the awnser is" +str(awnser))
# area(60,60)
