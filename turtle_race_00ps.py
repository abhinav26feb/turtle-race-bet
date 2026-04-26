import turtle
import random

isRace = False
screen = turtle.Screen()
screen.setup(width=500, height=400)
user_bet = screen.textinput(title="Make your bet",prompt="On which color you want to bet on?")

colors = ["red", "orange", "yellow", "green", "blue", "purple"]
y_coordinates = [80,50,20,-10,-40,-70]
all_turtles = []

for turtle_count in range(0,6):
    new_turtle = turtle.Turtle(shape="turtle")
    new_turtle.penup()
    new_turtle.color(colors[turtle_count])
    new_turtle.goto(x= -230, y= y_coordinates[turtle_count])
    # new_turtle.pendown()
    all_turtles.append(new_turtle)

if user_bet:
    isRace = True

while isRace:
    for turtle in all_turtles:
        if turtle.xcor() > 230:
            isRace = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print("You win!")
            else:
                print("You lose!")
            print(f"You bet on {user_bet},\nThe winner is {winning_color}")

        rand_distance = random.randint(0,10)
        turtle.forward(rand_distance)


screen.exitonclick()

