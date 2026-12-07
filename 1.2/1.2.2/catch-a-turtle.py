#a121_catch_a_turtle.py
#-----import statements-----
import turtle as trtl
import random as rand
import leaderboard as lb

#-----game configuration----
spot_color = "blue"
spot_size = 4
spot_shape = "circle"

score = 0

font_setup = ("Arial", 20, "normal")
spot = trtl.Turtle()

timer = 13
counter_interval = 1000   #1000 represents 1 second
timer_up = False


colors = ["red", "yellow", "blue", "purple", "green" ]
spot.shapesize(spot_size)

leaderboard_file_name = "a122_leaderboard.txt"
player_name = input("Enter player name: ")

#-----initialize turtle-----

spot.shape(spot_shape)
spot.shapesize(spot_size)
spot.color(spot_color)


score_writer = trtl.Turtle()
score_writer.shapesize(1)
score_writer.color("white")
score_writer.penup()
score_writer.hideturtle()
score_writer.goto(200,130)

counter = trtl.Turtle()
counter.color("red")
counter.penup()
counter.hideturtle()
#-----game functions--------
def spot_clicked(x, y):
    global timer_up
    if timer_up == False:
        change_postition()
        update_score()
    else:
        spot.hideturtle()

def countdown():
  global timer, timer_up
  counter.clear()
  counter.goto(-200, 200)
  counter.write("Timer: " + str(timer), font=font_setup)
  if timer <= 0:
    counter.write("Time's Up", font=font_setup)
    timer_up = True
  else:
    counter.write("Timer: " + str(timer), font=font_setup)
    timer -= 1
    counter.getscreen().ontimer(countdown, counter_interval)

def change_postition():
    new_xpos = rand.randint(-200, 200)
    new_ypos = rand.randint(-150, 150)
    spot.goto(new_xpos, new_ypos)

def update_score():
    global score
    print("Score " + str(score))
    score += 1
    score_writer.clear()
    score_writer.write(score, font = font_setup)
spot.penup()

def color():
    global spot_color
    spot.color = (rand.choice(colors))


color()

# CODE TO ADD
# Add this function to your game code

# manages the leaderboard for top 5 scorers
def manage_leaderboard():

  global score
  global spot

  # get the names and scores from the leaderboard file
  leader_names_list = lb.get_names(leaderboard_file_name)
  leader_scores_list = lb.get_scores(leaderboard_file_name)

  # show the leaderboard with or without the current player
  if (len(leader_scores_list) < 5 or score >= leader_scores_list[4]):
    lb.update_leaderboard(leaderboard_file_name, leader_names_list, leader_scores_list, player_name, score)
    lb.draw_leaderboard(True, leader_names_list, leader_scores_list, spot, score)

  else:
    lb.draw_leaderboard(False, leader_names_list, leader_scores_list, spot, score)


# CODE TO ADD
if timer <= 0:
  counter.write("Time's Up", font=font_setup)
  timer_up = True
  manage_leaderboard()
else:
  ...

animals_list = ["Pat, Jill, Bill"]

animal = animals_list[0]
print(animal)
#-----events----------------
spot.onclick(spot_clicked)




wn = trtl.Screen()
wn.bgcolor("Black")
wn.ontimer(countdown, counter_interval)
wn.mainloop()



