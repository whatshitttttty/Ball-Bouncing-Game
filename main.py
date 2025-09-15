# Todo screen/paddles and movements/ ball and movement / collision and bounce boundary wall
# Todo scoreboard/ middle line/ detect when paddle misses/ keep score
from turtle import Turtle,Screen
from bars import Bar
from scoreboard import Scoreboard
from ball import Ball
import time


screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor('black')
screen.title("Pong Game")
screen.listen()
screen.tracer(0)

right_peddle =Bar((350,0))
left_peddle =Bar((-350,0))
left_score = Scoreboard((-60,280))
right_score = Scoreboard((60,280))
ball = Ball()
i = 0

screen.onkey(right_peddle.up, key="Up")
screen.onkey(right_peddle.down, key="Down")
screen.onkey(left_peddle.up, key="w")
screen.onkey(left_peddle.down, key="s")

Game_Is_On = True
while Game_Is_On:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    if ball.ycor() > 290 or ball.ycor() < -290:
        ball.y_bounce()

    # detect collision between paddle and ball
    if ball.xcor() > 320 and ball.distance(right_peddle) < 50 or ball.xcor() < -320 and ball.distance(left_peddle) < 50:
        ball.x_bounce()


    if ball.xcor() < -380:
        ball.reset_position()
        right_score.clear()
        right_score.get_score()
    elif ball.xcor() > 380:
        ball.reset_position()
        left_score.clear()
        left_score.get_score()

# screen.onkey(bars.leftup,key="W")
# screen.onkey(bars.leftdown,key="S")









screen.exitonclick()
