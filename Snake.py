from turtle import Turtle

POSITION = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0


class Snake:
    def __init__(self):
        self.snake_list = []
        self.create_snake()
        self.snake_head = self.snake_list[0]

    def snake_list_full(self, p):
        serpent = Turtle(shape="square")
        serpent.color("white")
        serpent.penup()
        serpent.goto(p)
        self.snake_list.append(serpent)

    def create_snake(self):
        #this method will create three serpents each at the POSITION above (next to each other)
        for p in POSITION:
            self.snake_list_full(p)

    def extend_snake_list(self):
        #take the snake extension to the position behind the first snake at index 0
        self.snake_list_full(self.snake_list[-1].position())

    def move_the_snakes(self):
        for num in range(len(self.snake_list) - 1, 0, -1):
            """this is the range of 2, 1. 0 is not included"""
            # creating the coordinate of the snake in the next segment to the right
            new_x = self.snake_list[num - 1].xcor()
            new_y = self.snake_list[num - 1].ycor()
            """The snake in any segment (for example @ index 2. num=2) should go to the position of the next segment to the right (for example i.e @ index 1)"""
            self.snake_list[num].goto(new_x, new_y)
        # Because snake in the fist segment doesn't  have any segment next to it (by the right). We have to create this.
        self.snake_head.forward(MOVE_DISTANCE)

    def reset_snake(self):
        #send the old snake on the screen to a far off destination
        for serp in self.snake_list:
            serp.goto(500, 500)

        self.snake_list.clear()
        self.create_snake()
        self.snake_head = self.snake_list[0]

    def up(self):
        if self.snake_head.heading() != DOWN:
            self.snake_head.setheading(UP)

    def down(self):
        if self.snake_head.heading() != UP:
            self.snake_head.setheading(DOWN)

    def left(self):
        if self.snake_head.heading != RIGHT:
            self.snake_head.setheading(LEFT)

    def right(self):
        if self.snake_head.heading != LEFT:
            self.snake_head.setheading(RIGHT)
