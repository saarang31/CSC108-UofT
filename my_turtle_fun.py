import turtle

x= 50
y= 30

if x>=y: #This draws a cross hair for a gun with aim-sights
    count = 0
    while count<4:
        turtle.color("red")
        turtle.speed(99999)
        turtle.forward(100)
        turtle.right(90)
        turtle.back(100) 
        count+=1
        
elif x<=y:
    count = 0
    while count<4:
        turtle.color("green")
        turtle.speed(99999)
        turtle.forward(100)
        turtle.right(90)
        turtle.forward(50)
        turtle.right(90)
        
        count+=1
        turtle.penup()
    
        
    
