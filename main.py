from turtle import Turtle,Screen
import snake
import time
from score import Score
from food import Food
s=Screen()
s.bgcolor("black")
s.title("MY SNAKE GAME !!!")
s.setup(width=600,height=600)
s.listen()
f=Food()
snake=snake.Snake()
s.tracer(0)
score = Score()
s.onkey(key="Up",fun=snake.up)
s.onkey(key="Down",fun=snake.down)
s.onkey(key="Left",fun=snake.left)
s.onkey(key="Right",fun=snake.right)

game_on=True
while game_on:
    s.update()
    time.sleep(0.1)
    snake.move()
    if snake.head.distance(f)< 15:
        score.collision_food()
        snake.extend()
        f.refresh()

    if snake.head.xcor()> 280 or snake.head.xcor() <-300 or snake.head.ycor()> 300 or  snake.head.ycor()<-280:
        game_on=False
        score.game_over()

    for seg in snake.segments[1:] :

        if snake.head.distance(seg)<10:
            game_on=False
            score.game_over()





s.exitonclick()