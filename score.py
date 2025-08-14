from turtle import Turtle

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.goto(0,260)
        self.count =0
        self.color("white")

        self.collision_food()

    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER ", align="center", font=("Arial", 24, "normal"))

    def collision_food(self):
        self.clear()
        self.write(f"Score =  {self.count}", align="center", font=("Arial",24,"normal"))
        self.count += 1