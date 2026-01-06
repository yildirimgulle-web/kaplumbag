import turtle

ekran=turtle.Screen()
ekran.bgcolor("red")

kalem=turtle.Turtle()

kalem.pensize(5)
kalem.speed(10)
kalem.color("white")
"""kalem.up()
kalem.goto(-100,200)
kalem.down()
turtle.colormode(255)
for k in range (11):
    kalem.color((10 * k, 255 - k * 5, 15 * k))
    for i in range (8):

        kalem.color((10*i, 255-i*5, 15*i))
        kalem.right(45)
        kalem.forward(50)

    kalem.circle(15)
    kalem.right(65)"""
kalem.up()
kalem.goto(100,100)
kalem.down()
kalem.begin_fill()
for i in range(5):

    kalem.forward(100)
    kalem.right(144)

kalem.end_fill()

kalem.up()
kalem.goto(-100,-20)
kalem.down()

kalem.begin_fill()
kalem.circle(100)
kalem.end_fill()

kalem.up()
kalem.goto(-70,2)
kalem.down()

kalem.begin_fill()
kalem.color("red")
kalem.circle(80)
kalem.end_fill()
turtle.done()
kjhkjh