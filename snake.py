
from turtle import Turtle

position = [(0,0),(-20,0),(-40,0)]
MOVE=20
UP=90
DOWN=270
LEFT=180
RIGHT=0

class Snake :
    def __init__(self):
        self.segments =[]
        self.create_snake()
        self.head=self.segments[0]

    def create_snake(self):
        for p in position:
            self.add_segment(p)

    def add_segment(self,p):
        new_t = Turtle(shape="square")
        new_t.penup()
        new_t.color("white")
        new_t.goto(p)
        self.segments.append(new_t)

    def extend(self):
        self.add_segment(self.segments[-1].position())

    # def tail_col(self):
    #     if self.head.position() in self.segments:
    #         return True
    #     return False

    def move(self):
        for seg in range(len(self.segments) - 1, 0, -1):
            x = self.segments[seg - 1].xcor()
            y = self.segments[seg - 1].ycor()
            self.segments[seg].goto((x, y))
        self.head.forward(MOVE)

    def up(self):
        if self.head.heading()!=DOWN:
            self.head.setheading(UP)
    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)
    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)
    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)