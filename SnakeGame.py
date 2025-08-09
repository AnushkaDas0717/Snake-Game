#-------------------------------------------------------------------------------
# Name:        module1
# Purpose:
#
# Author:      SANJIB KUMAR DAS
#
# Created:     02-02-2025
# Copyright:   (c) SANJIB KUMAR DAS 2025
# Licence:     <your licence>
#-------------------------------------------------------------------------------

from tkinter import *
import random

GAME_WIDTH = 700
GAME_HEIGHT = 700
SPEED = 120
SPACE_SIZE = 50
BODY_PART = 7
SNAKE_COLOUR = "#DD33FF"
FOOD_COLOUR = "#33B5FF"
BG_COLOUR = "#000000"


class Snake:
    def __init__(self):
        self.bodysize = BODY_PART
        self.coordinates = []
        self.squares = []

        for i in range(0,BODY_PART):
            self.coordinates.append([0,0])

        for x,y in self.coordinates:
            square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOUR, tag = "snake" )
            self.squares.append(square)
class Food:
    def __init__(self):
        x = random.randint(0,(GAME_WIDTH//SPACE_SIZE)-1) * SPACE_SIZE
        y = random.randint(0,(GAME_HEIGHT//SPACE_SIZE)-1) * SPACE_SIZE
        self.coordinate(x,y)

    def coordinate(self, x, y):
        self.x = x
        self.y = y

        canvas.create_oval(x,y,x + SPACE_SIZE, y + SPACE_SIZE, fill = FOOD_COLOUR, tag = "food")

def next_move(snake, food):

    x, y = snake.coordinates[0]

    if direction == "up":
       y -= SPACE_SIZE
    elif direction == "down":
       y += SPACE_SIZE
    elif direction == "left":
       x -= SPACE_SIZE
    elif direction == "right":
       x += SPACE_SIZE

    if x < 0:
        x = GAME_WIDTH - SPACE_SIZE
    elif x >= GAME_WIDTH:
        x = 0
    if y < 0:
        y = GAME_HEIGHT - SPACE_SIZE
    elif y >= GAME_HEIGHT:
        y = 0

    snake.coordinates.insert(0,(x,y))

    square = canvas.create_rectangle(x,y,x+SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOUR)

    snake.squares.insert(0,square)

    if x == food.x and y == food.y:

        global score

        score+= 10

        label.config(text = "Score:{}".format(score))

        canvas.delete("food")

        food = Food()

    else:

        del snake.coordinates[-1]

        canvas.delete(snake.squares[-1])

        del snake.squares[-1]

    window.after(SPEED,next_move,snake,food)

    if (x, y) in snake.coordinates[1:]:
        game_over()


def change_direction(new_direction):

    global direction

    if new_direction=='left':
       if direction!='right':
          direction= new_direction
    elif new_direction=='right':
       if direction!='left':
          direction= new_direction
    elif new_direction=='up':
       if direction!='down':
          direction= new_direction
    elif new_direction=='down':
       if direction!='up':
          direction= new_direction


def game_over():
    canvas.delete("all")
    canvas.create_text(
        GAME_WIDTH // 2, GAME_HEIGHT // 2 + 20,
        text="LOOSER HAHH!!!",
        font=("Helvetica", 24),
        fill="red"
        )


window = Tk()
window.title("NOM NOM NOM")
window.resizable(False, False)
score= 0
direction= 'down'
label = Label(window, text="Score:{}".format(score), font=("consolas",30))
label.pack()
canvas = Canvas(window,bg = BG_COLOUR, height = GAME_HEIGHT, width = GAME_WIDTH)
canvas.pack()

food = Food()

snake = Snake()

next_move(snake,food)

window.bind('<Left>', lambda when:change_direction('left'))
window.bind('<Right>', lambda when:change_direction('right'))
window.bind('<Up>', lambda when:change_direction('up'))
window.bind('<Down>', lambda when:change_direction('down'))

window.mainloop()
