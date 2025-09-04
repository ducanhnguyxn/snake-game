from turtle import Turtle
ALIGHTMENT = "center"
FONT = ("Arial", 18, "normal")
FONTT = ("Arial", 30, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.hideturtle()
        self.update_score()
    
    def update_score (self):
        self.write(f"Score: {self.score}", align=ALIGHTMENT, font=FONT)

    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER, GA` VL", align =ALIGHTMENT, font=FONTT)

    def increase_score(self):
        self.score += 1
        self.clear()
        self.update_score()
