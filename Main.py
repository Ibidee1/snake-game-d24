#TODO import the necessary classes and modules
from turtle import Screen
import time
from Snake import Snake
from Food import Food
from Scoreboard import Score_board

#TODO setup the screen
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My snake game.")
screen.tracer(0)

#TODO initiate the classes
snake = Snake()
food = Food()
score = Score_board()

#TODO setting the keypad
screen.listen()
screen.onkey(fun=snake.up, key="Up")
screen.onkey(fun=snake.down, key="Down")
screen.onkey(fun=snake.left, key="Left")
screen.onkey(fun=snake.right, key="Right")

game_is_on = True
while game_is_on:
    #TODO refresh and show the animation
    time.sleep(0.2)
    screen.update()

    #TODO detect collision with wall
    if snake.snake_head.xcor() > 280 or snake.snake_head.xcor() < -280 or snake.snake_head.ycor() > 280 or snake.snake_head.ycor() < -280:
        score.reset_score()
        snake.reset_snake()

    snake.move_the_snakes()

    #TODO detect collision with food
    if snake.snake_head.distance(food) < 15:
        food.refresh()
        snake.extend_snake_list()
        score.increase_score()

    #TODO Detect collision with tails
    for snaky in snake.snake_list[1:]:
        if snake.snake_head.distance(snaky) < 10:
            score.reset_score()
            snake.reset_snake()

screen.exitonclick()
