import turtle as trtl

# Setup Turtles
maze_draw = trtl.Turtle()
maze_draw.left(90)
maze_draw.pensize(8)

# Defaults
num_walls = 25
wall_length = 15
increment = 15

for steps in range(num_walls):
    maze_draw.forward(wall_length)
    maze_draw.left(90)
    wall_length += increment


    if steps > 4:
        maze_draw.forward(10)

        maze_draw.penup()
        maze_draw.forward(increment * 2)
        maze_draw.pendown()


        maze_draw.forward(wall_length - 10 - (increment * 2))
    else:
        maze_draw.forward(wall_length)

maze_draw.left(90)

wn = trtl.Screen()
wn.mainloop()