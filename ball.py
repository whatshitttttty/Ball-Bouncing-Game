from turtle import Turtle

DISTANCE = 10
DEGREE = 45
SPEED = 0.1
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.color('white')
        self.shape('circle')
        self.shapesize(stretch_wid=1, stretch_len=1)
        self.move_speed = SPEED
        self.x =10
        self.y =10
    def move(self):
        new_xcor = self.xcor() + self.x
        new_ycor = self.ycor() + self.y
        self.goto(new_xcor, new_ycor)

    def y_bounce(self):
        self.y *= -1
    def x_bounce(self):
        self.x *= -1
        self.move_speed *= 0.9

    def reset_position(self):
        self.home()
        self.x_bounce()
        self.move_speed = 0.1







