# build 1
print("Thanks for playing this game. Game by Asuha-Developer. Build 1. Created with Python.")
print("It is recommended to set the screen resolution to 600x600 or higher. Use numbers to change the color of the snake. p - pause key. Use the English keyboard layout to control")

# Import libraries
import turtle
import time
import random

# Function to ask for difficulty level
def get_difficulty_level():
    while True:
        level = input("Select difficulty level (easy/medium/hard): ")
        if level.lower() in ['easy', 'medium', 'hard']:
            return level.lower()
        else:
            print("Please select one of the suggested difficulty levels.")

# Function to pause or resume the game
def toggle_pause():
    global paused
    if paused:
        paused = False
        # Remove pause message
        pause_text.clear()
    else:
        paused = True
        # Display pause message
        pause_text.write("Pause", align="center", font=("Arial", 50, "normal"))

# Function to ask user for screen resolution
def get_screen_resolution():
    while True:
        try:
            width = int(input("Enter screen width: "))
            height = int(input("Enter screen height: "))
            return width, height
        except ValueError:
            print("Please enter a numeric value.")

# Function to create grid depending on difficulty level
def create_grid(difficulty):
    if difficulty == 'easy':
        grid_size = 20
    elif difficulty == 'medium':
        grid_size = 30
    else:  # 'hard'
        grid_size = 40
    return grid_size

# Get screen resolution from user
screen_width, screen_height = get_screen_resolution()

# Ask for difficulty level
difficulty_level = get_difficulty_level()

# Grid settings
grid_size = create_grid(difficulty_level)
grid_width = screen_width
grid_height = screen_height
grid_rows = grid_height // grid_size
grid_columns = grid_width // grid_size

# Screen settings
screen = turtle.Screen()
screen.title("Snake")
screen.setup(width=screen_width, height=screen_height)
screen.bgcolor("black")
screen.tracer(0)

# Game start time
start_time = time.time()

# Score
score = 0

# Create object to display pause message
pause_text = turtle.Turtle()
pause_text.color("white")
pause_text.penup()
pause_text.hideturtle()
pause_text.goto(0, 0)

# Pause state initialization
paused = False

# Set key handler for pause
screen.listen()
screen.onkeypress(toggle_pause, "p")  # Press p to pause

# Function to display game time
def display_time():
    current_time = time.time() - start_time
    time_display.clear()
    time_display.write("Time: {:.0f} sec".format(current_time), align="center", font=("Courier", 14, "normal"))

# Create object to display time
time_display = turtle.Turtle()
time_display.color("white")
time_display.penup()
time_display.hideturtle()
time_display.goto(0, screen.window_height() // 2 - 30)

# Create object to display score
score_display = turtle.Turtle()
score_display.speed(0)
score_display.color("white")
score_display.penup()
score_display.hideturtle()
score_display.goto(screen_width // 2 - 100, screen_height // 2 - 30)
score_display.write("Score: {}".format(score), align="right", font=("Courier", 14, "normal"))

# Create object to display FPS
fps_display = turtle.Turtle()
fps_display.speed(0)
fps_display.color("white")
fps_display.penup()
fps_display.hideturtle()
fps_display.goto(-screen_width // 2 + 10, screen_height // 2 - 30)
fps_display.write("FPS: 0", align="left", font=("Courier", 14, "normal"))

# Create text object to display "Game Over"
game_over = turtle.Turtle()
game_over.color("white")
game_over.hideturtle()
game_over.penup()
game_over.goto(0, 0)

# Function to display difficulty level
def display_difficulty_level(level):
    level_display.clear()
    level_display.write("Difficulty: {}".format(level.capitalize()), align="center", font=("Courier", 14, "normal"))

# Create text object to display difficulty level
level_display = turtle.Turtle()
level_display.color("white")
level_display.penup()
level_display.hideturtle()
level_display.goto(0, screen.window_height() // 2 - 50)
display_difficulty_level(difficulty_level)  # Show initial difficulty level

# Variables for FPS counter
last_frame_time = time.time()
frames_counter = 0

# Function to update score display
def update_score():
    score_display.clear()
    score_display.write("Score: {}".format(score), align="right", font=("Courier", 14, "normal"))

# Function to update FPS display
def update_fps():
    global last_frame_time, frames_counter

    current_time = time.time()
    frames_counter += 1

    if current_time - last_frame_time >= 1:
        fps = frames_counter / (current_time - last_frame_time)
        fps_display.clear()
        fps_display.write("FPS: {:.2f}".format(fps), align="left", font=("Courier", 14, "normal"))
        last_frame_time = current_time
        frames_counter = 0

# Movement directions
UP = 0
DOWN = 1
LEFT = 2
RIGHT = 3

# Colors
head_color = "white"
body_color = "gray"
food_color = "red"

# Functions to change snake color
def change_snake_color_to_red():
    global body_color
    body_color = "red"

def change_snake_color_to_green():
    global body_color
    body_color = "green"

def change_snake_color_to_blue():
    global body_color
    body_color = "blue"

def change_snake_color_to_yellow():
    global body_color
    body_color = "yellow"

def change_snake_color_to_gray():
    global body_color
    body_color = "gray"

def change_snake_color_to_purple():
    global body_color
    body_color = "purple"

def change_snake_color_to_pink():
    global body_color
    body_color = "pink"

def change_snake_color_to_black():
    global body_color
    body_color = "black"

def change_snake_color_to_brown():
    global body_color
    body_color = "brown"

def change_snake_color_to_white():
    global body_color
    body_color = "white"

# Set keys to change snake color
screen.listen()
screen.onkeypress(change_snake_color_to_black, "0")
screen.onkeypress(change_snake_color_to_red, "1")
screen.onkeypress(change_snake_color_to_green, "2")
screen.onkeypress(change_snake_color_to_blue, "3")
screen.onkeypress(change_snake_color_to_yellow, "4")
screen.onkeypress(change_snake_color_to_gray, "5")
screen.onkeypress(change_snake_color_to_purple, "6")
screen.onkeypress(change_snake_color_to_pink, "7")
screen.onkeypress(change_snake_color_to_brown, "8")
screen.onkeypress(change_snake_color_to_white, "9")

# Create food
def create_food():
    food = turtle.Turtle()
    food.shape("square")
    food.color(food_color)
    food.penup()
    food.goto(random.randint(-grid_columns // 2 + 1, grid_columns // 2 - 1) * grid_size,
              random.randint(-grid_rows // 2 + 1, grid_rows // 2 - 1) * grid_size)
    return food

# Create snake
def create_snake():
    snake = []
    head = turtle.Turtle()
    head.shape("square")
    head.color(head_color)
    head.penup()
    head.goto(0, 0)
    head.direction = RIGHT
    snake.append(head)
    return snake

# Change snake direction
def go_up():
    if snake[0].direction != DOWN:
        snake[0].direction = UP

def go_down():
    if snake[0].direction != UP:
        snake[0].direction = DOWN

def go_left():
    if snake[0].direction != RIGHT:
        snake[0].direction = LEFT

def go_right():
    if snake[0].direction != LEFT:
        snake[0].direction = RIGHT

# Check for collisions
def check_collision():
    if (snake[0].xcor() > grid_width / 2 - grid_size or
        snake[0].xcor() < -grid_width / 2 + grid_size or
        snake[0].ycor() > grid_height / 2 - grid_size or
        snake[0].ycor() < -grid_height / 2 + grid_size):
        return True

    for segment in snake[1:]:
        if snake[0].distance(segment) < 1:
            return True

    return False

# Update screen
def update_screen():
    screen.update()
    time.sleep(0.1)

# Game controls
screen.listen()
screen.onkey(go_up, "w")
screen.onkey(go_down, "s")
screen.onkey(go_left, "a")
screen.onkey(go_right, "d")

# Game initialization
snake = create_snake()
food = create_food()

while True:
    screen.update()

    # Check if pause key is pressed
    screen.onkeypress(toggle_pause, "p")

    # Pause game loop if paused
    while paused:
        time.sleep(0.1)
        screen.update()

    # Move snake
    for i in range(len(snake) - 1, 0, -1):
        x = snake[i - 1].xcor()
        y = snake[i - 1].ycor()
        snake[i].goto(x, y)

    if snake[0].direction == UP:
        snake[0].sety(snake[0].ycor() + grid_size)
    elif snake[0].direction == DOWN:
        snake[0].sety(snake[0].ycor() - grid_size)
    elif snake[0].direction == LEFT:
        snake[0].setx(snake[0].xcor() - grid_size)
    elif snake[0].direction == RIGHT:
        snake[0].setx(snake[0].xcor() + grid_size)

    # Check collisions
    if check_collision():
        # Display "Game Over"
        game_over.write("Game Over", align="center", font=("Arial", 50, "normal"))
        # Wait 5 seconds
        screen.update()
        time.sleep(5)
        # End game
        break

    # Check for food
    if snake[0].distance(food) < 1:
        food.goto(random.randint(-grid_columns // 2 + 1, grid_columns // 2 - 1) * grid_size,
                  random.randint(-grid_rows // 2 + 1, grid_rows // 2 - 1) * grid_size)

        new_segment = turtle.Turtle()
        new_segment.shape("square")
        new_segment.color(body_color)
        new_segment.penup()
        snake.append(new_segment)
        
        # Increase score
        score += 1
        update_score()

    # Update FPS counter
    update_fps()
    update_screen()

    display_time()
    time.sleep(0.0001)
