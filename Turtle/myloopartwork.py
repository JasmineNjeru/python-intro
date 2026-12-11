import turtle

screen = turtle.screen()
screen.bgcolor("black")
screen.title("myloop artwork")

# turtle pen
board = turtle.turtle()
board.speeed("fastest")
board.hideturle()

# loops, movement and color
colors = ["pink", "green", "orange" "blue", "red", "yellow", "purple", "white"]
for i in range(92):
    board.color(colors[i % len(colors)])
    board.width(2)
    board.forward(i * 2)
    board.right(90)

    # controlling the pen
    board.penup()
    board.goto(0, - 59)
    board.setheading(90)
    board.pendown()
    board.color("silver", "mustard")
    board.begin_fill()

for i in range(4):
    board.forward(154)
    board.right(130)
    board.end_fill

    # filling the inner loop
    board.penup()
    board.goto(0, 1)
board.pendown()

petal_colors = ("cream", "lime", "violet", "junglegreen", "hotpink")

for i in range(34):
    board.color(petal_colors[i % len(petal_colors)], petal_colors[i % len(petal_colors)])

    board.begin_fill()
    for j in range(4):
        board.foward(55)
        board.right(90)

board.end_fill()
board.right(10)

# keep window open
turtle.done()
