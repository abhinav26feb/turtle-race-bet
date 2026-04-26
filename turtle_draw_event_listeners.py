import turtle
t = turtle.Turtle()

def move_forward():
    t.forward(20)

def turn_left():
    t.left(90)

def turn_right():
    t.right(90)

def backward():
    t.backward(20)

def clockwise():
    t.right(10)
    t.forward(20)

def anticlockwise():
    t.left(10)
    t.forward(20)


screen = turtle.Screen()
screen.listen()
screen.onkey(move_forward, "Up" )
screen.onkey(turn_left, "Left")
screen.onkey(turn_right, "Right")
screen.onkey(backward, "Down")
screen.onkey(clockwise, "E")
screen.onkey(anticlockwise, "Q")


screen.exitonclick()

