from turtle import Turtle

INCREMENT = 20

class Bar(Turtle):
    def __init__(self,position):
        super().__init__()
        self.penup()
        self.color('white')
        self.shape('square')
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.goto(position)
    def up(self):
        if self.ycor() < 300:
            new_ycor = self.ycor() + INCREMENT
            self.goto(self.xcor(), new_ycor)
    def down(self):
        if self.ycor() > -300:
            new_ycor = self.ycor() - INCREMENT
            self.goto(self.xcor(), new_ycor)


