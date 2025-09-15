from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self,pos):
        super().__init__()
        self.score = 0
        self.penup()
        self.hideturtle()
        self.color('white')
        self.goto(pos)
        self.write(f"Score : {self.score}", align="center", font=("Courier", 14, "normal"))

    def get_score(self):
        self.score += 1
        self.write(f"Score : {self.score}", align="center", font=("Courier", 14, "normal"))
