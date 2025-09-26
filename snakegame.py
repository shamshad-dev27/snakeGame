import turtle
import time
import random
bodies=[]
delay=0.1
sc=0
hc=0
# creat screen
s=turtle.Screen()
s.title("snakegame")
s.bgcolor("light blue")
s.setup(width=600,height=600)
# creat a head
head=turtle.Turtle()
head.shape("circle")
head.speed(0)
head.color("blue")
head.fillcolor("red")
head.penup()
head.goto(0,0)
head.direction="Stop"
#creat a food
food=turtle.Turtle()
food.shape("circle")
food.color("green")
food.penup()
food.ht()
food.goto(-130,120)
food.st()
#creat a score boad
sb=turtle.Turtle()
sb.penup()
sb.ht()
sb.goto(-250,250)
sb.write("score:0  |  highestscore:0")

#creat a function
def moveLeft():
    if head.direction!="Rigth":
        head.direction="Left"

def moveRight():
    if head.direction!="Left":
        head.direction="Right"

def moveUp():
    if head.direction!="Down":
        head.direction="Up"
def moveDown():
    if head.direction!="Up":
        head.direction="Down"
def moveStop():
    head.direction="Stop"
def move():
    if head.direction=="Up":
        y=head.ycor()
        head.sety(y+20)
    if head.direction=="Down":
        y=head.ycor()
        head.sety(y-20)
    if head.direction=="Left":
        x=head.xcor()
        head.setx(x-20)
    if head.direction=="Right":
        x=head.xcor()
        head.setx(x+20)
# event handling
s.listen()
s.onkey(moveUp,"Up")
s.onkey(moveDown,"Down")
s.onkey(moveLeft,"Left")
s.onkey(moveRight,"Right")
s.onkey(moveStop,"space")
while True:
    s.update()
    if head.xcor()>290:
        head.setx(-290)
    if head.xcor()<-290:
        head.setx(290)
    if head.ycor()>290:
        head.sety(-290)
    if head.ycor()<-290:
        head.sety(290)
    #creat a food
    if head.distance(food)<20:
        x=random.randint(-290,290)
        y=random.randint(-290,290)
        food.goto(x,y)
        #creat a body
        body=turtle.Turtle()
        body.shape("square")
        body.color("red")
        body.penup()
        body.speed(0)
        bodies.append(body)
        sc=sc+100
        delay =delay-0.001
        if sc>hc:
             hc=sc
             sb.clear()
             sb.write("score:{}  |  highestscore:{}".format(sc,hc))
        else:
            sb.clear()
            sb.write("score:{}  |  highestscore:{}".format(sc,hc))
            
    for i in range(len(bodies)-1,0,-1):
        x=bodies[i-1].xcor()
        y=bodies[i-1].ycor()
        bodies[i].goto(x,y)
    if len(bodies)>0:
        x=head.xcor()
        y=head.ycor()
        bodies[0].goto(x,y)

    move()
    for body in bodies:
         if body.distance(head)<20:
             time.sleep(1)
             head.goto(0,0)
             head.direction="Stop"
             for body in bodies:
                 body.ht()
             bodies.clear()
             sc=0
             delay=0.1
             sb.clear()
             sb.write("score:{}  |   highestscore:{}".format(sc,hc))
    time.sleep(delay)
s.mainloop()
            
       
        
