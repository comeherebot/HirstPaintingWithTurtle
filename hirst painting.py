from turtle import *
import random
tim= Turtle()
screen= Screen()

'''Extract colors from image'''

from colorgram import *
store=[]
colors = colorgram.extract("image.jpeg", 38)
# first_color= colors[0]
# rgb =first_color.rgb
for color in colors:
    rgb =color.rgb
    my_color = (rgb.r,rgb.g,rgb.b)
    store.append(my_color)
print(store)

color_list= [(234, 225, 83), (195, 8, 69), (231, 54, 132), (194, 164, 15), (112, 178, 214), (199, 77, 15), (216, 162, 101), (34, 187, 112), (29, 104, 167), (14, 23, 64), (20, 29, 168), (212, 136, 175), (231, 224, 7), (197, 34, 130), (15, 181, 210), (231, 167, 197), (126, 189, 163), (10, 48, 29), (40, 131, 75), (141, 217, 203), (61, 22, 10), (60, 13, 27), (108, 91, 210), (235, 64, 34), (131, 217, 230), (183, 17, 9), (12, 96, 52), (166, 182, 235), (242, 167, 153), (10, 85, 102), (252, 5, 48), (66, 94, 8), (248, 13, 10), (14, 48, 249)] # after removing similar colors like white

colormode(255) #for rgb color use

'''My code'''

penup()
hideturtle()
goto(-500,-250)
row_count = 0
while row_count<10:
    for i in range(10):

        dot(20,random.choice (color_list))
        fd (50)
    setx (-500)
    sety(ycor()+50)
    row_count+=1


'''Solution'''

tim.penup()
tim.hideturtle()
tim.setheading(225)
tim.forward(300)
tim.setheading(0)
number_of_dots = 100

for dot_count in range(1, number_of_dots + 1):
    tim.dot(20, random.choice(color_list))
    tim.forward(50)

    if dot_count % 10 == 0:
        tim.setheading(90)
        tim.forward(50)
        tim.setheading(180)
        tim.forward(500)
        tim.setheading(0)