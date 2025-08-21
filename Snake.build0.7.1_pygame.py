# importing libraries
import pygame
import time
import random

snake_speed = 5

snake2_speed = 5

# Window size
window_x = int(input('Enter screen width: '))
window_y = int(input('Enter screen height: '))

# defining colors
black = pygame.Color(0, 0, 0)
white = pygame.Color(255, 255, 255)
red = pygame.Color(255, 0, 0)
green = pygame.Color(0, 255, 0)
blue = pygame.Color(0, 0, 255)
yellow = pygame.Color(255, 255, 0)

# Initialising pygame
pygame.init()

# Initialise game window
pygame.display.set_caption('Snake')
game_window = pygame.display.set_mode((window_x, window_y))

# FPS (frames per second) controller
fps = pygame.time.Clock()

# defining snake default position
snake_position = [100, 50]

# defining second snake default position
snake2_position = [200, 50]

# defining first 4 blocks of snake body
snake_body = [[100, 50],
              [90, 50],
              [80, 50],
              [70, 50]]

# defining first 4 blocks of second snake body
snake2_body = [[200, 50],
               [210, 50],
               [220, 50],
               [230, 50]]

# fruit position
fruit_position = [random.randrange(1, (window_x // 10)) * 10,random.randrange(1, (window_y // 10)) * 10]

fruit_spawn = True

# setting default snake direction towards
# right
direction = 'RIGHT'
change_to = direction

# default second snake direction
direction2 = 'RIGHT'
change_to2 = direction2


# initial score
score = 0

# start time
start_time = time.time()
time_limit = 100

# default snake color
snake_color = green

# displaying Score function
def show_score(choice, color, font, size):
    # creating font object score_font
    score_font = pygame.font.SysFont(font, size)

    # create the display surface object
    # score_surface
    score_surface = score_font.render('Score : ' + str(score), True, color)

    # create a rectangular object for the text
    # surface object
    score_rect = score_surface.get_rect()
    score_rect.topleft = (10, 5)

    # displaying text
    game_window.blit(score_surface, score_rect)


# displaying Time function
def show_time(color, font, size):
    # calculating remaining time
    elapsed_time = time.time() - start_time
    remaining_time = max(time_limit - int(elapsed_time), 0)

    # creating font object time_font
    time_font = pygame.font.SysFont(font, size)

    # create the display surface object
    # time_surface
    time_surface = time_font.render('Time : ' + str(remaining_time), True, color)

    # create a rectangular object for the text
    # surface object
    time_rect = time_surface.get_rect()
    time_rect.topright = (window_x - 10, 5)

    # displaying text
    game_window.blit(time_surface, time_rect)


# game over function
def game_over():
    # creating font object my_font
    my_font = pygame.font.SysFont('times new roman', 50)

    # creating a text surface on which text
    # will be drawn
    game_over_surface = my_font.render('Your Score is : ' + str(score), True, yellow)

    # create a rectangular object for the text
    # surface object
    game_over_rect = game_over_surface.get_rect()

    # setting position of the text
    game_over_rect.midtop = (window_x / 2, window_y / 4)

    # blit will draw the text on screen
    game_window.blit(game_over_surface, game_over_rect)
    pygame.display.flip()

    # after 2 seconds we will quit the program
    time.sleep(5)

    # deactivating pygame library
    pygame.quit()

    # quit the program
    quit()


# displaying FPS function
def show_fps(color, font, size):
    # get the current FPS
    current_fps = int(fps.get_fps())

    # creating font object fps_font
    fps_font = pygame.font.SysFont(font, size)

    # create the display surface object
    # fps_surface
    fps_surface = fps_font.render('FPS : ' + str(current_fps), True, color)

    # create a rectangular object for the text
    # surface object
    fps_rect = fps_surface.get_rect()
    fps_rect.bottomright = (window_x - 10, window_y - 5)

    # displaying text
    game_window.blit(fps_surface, fps_rect)


# displaying credits function
def show_credits(color, font, size):
    # creating font object credits_font
    credits_font = pygame.font.SysFont(font, size)

    # create the display surface object
    # credits_surface
    credits_surface = credits_font.render('By Asuha-Developer and my friend', True, color)

    # create a rectangular object for the text
    # surface object
    credits_rect = credits_surface.get_rect()
    credits_rect.center = (window_x // 2, window_y - 15)

    # displaying text
    game_window.blit(credits_surface, credits_rect)


# displaying build version function
def show_build_version(color, font, size):
    # creating font object build_font
    build_font = pygame.font.SysFont(font, size)

    # create the display surface object
    # build_surface
    build_surface = build_font.render('build0.7.1', True, color)

    # create a rectangular object for the text
    # surface object
    build_rect = build_surface.get_rect()
    build_rect.bottomleft = (10, window_y - 5)

    # displaying text
    game_window.blit(build_surface, build_rect)


# displaying "Get 200 points" function
def show_goal(color, font, size):
    # creating font object goal_font
    goal_font = pygame.font.SysFont(font, size)

    # create the display surface object
    # goal_surface
    goal_surface = goal_font.render('collect 200 points in 100 seconds', True, color)

    # create a rectangular object for the text
    # surface object
    goal_rect = goal_surface.get_rect()
    goal_rect.center = (window_x // 2, 20)

    # displaying text
    game_window.blit(goal_surface, goal_rect)


# Main Function
while True:

    # handling key events
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                change_to = 'UP'
            if event.key == pygame.K_DOWN:
                change_to = 'DOWN'
            if event.key == pygame.K_LEFT:
                change_to = 'LEFT'
            if event.key == pygame.K_RIGHT:
                change_to = 'RIGHT'
            if event.key == pygame.K_1:
                snake_color = red
            if event.key == pygame.K_2:
                snake_color = green
            if event.key == pygame.K_3:
                snake_color = blue
            if event.key == pygame.K_4:
                snake_color = yellow
            if event.key == pygame.K_5:
                snake_color = white
            if event.key == pygame.K_0:
                snake_color = black


# handling key events for the second snake
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                change_to2 = 'UP'
            if event.key == pygame.K_s:
                change_to2 = 'DOWN'
            if event.key == pygame.K_a:
                change_to2 = 'LEFT'
            if event.key == pygame.K_d:
                change_to2 = 'RIGHT'



    # If two keys pressed simultaneously
    # we don't want snake to move into two
    # directions simultaneously
    if change_to == 'UP' and direction != 'DOWN':
        direction = 'UP'
    if change_to == 'DOWN' and direction != 'UP':
        direction = 'DOWN'
    if change_to == 'LEFT' and direction != 'RIGHT':
        direction = 'LEFT'
    if change_to == 'RIGHT' and direction != 'LEFT':
        direction = 'RIGHT'


    # If two keys pressed simultaneously
    # we don't want the snake to move into two
    # directions simultaneously
    if change_to2 == 'UP' and direction2 != 'DOWN':
        direction2 = 'UP'
    if change_to2 == 'DOWN' and direction2 != 'UP':
        direction2 = 'DOWN'
    if change_to2 == 'LEFT' and direction2 != 'RIGHT':
        direction2 = 'LEFT'
    if change_to2 == 'RIGHT' and direction2 != 'LEFT':
        direction2 = 'RIGHT'


    # Moving the snake
    if direction == 'UP':
        snake_position[1] -= 10
    if direction == 'DOWN':
        snake_position[1] += 10
    if direction == 'LEFT':
        snake_position[0] -= 10
    if direction == 'RIGHT':
        snake_position[0] += 10

    # Moving the second snake
    if direction2 == 'UP':
        snake2_position[1] -= 10
    if direction2 == 'DOWN':
        snake2_position[1] += 10
    if direction2 == 'LEFT':
        snake2_position[0] -= 10
    if direction2 == 'RIGHT':
        snake2_position[0] += 10


    # Snake body growing mechanism
    # if fruits and snakes collide then scores
    # will be incremented by 10
    snake_body.insert(0, list(snake_position))
    if snake_position[0] == fruit_position[0] and snake_position[1] == fruit_position[1]:
        score += 10
        snake_speed += 1
        fruit_spawn = False
    else:
        snake_body.pop()

    if not fruit_spawn:
        fruit_position = [random.randrange(1, (window_x // 10)) * 10,
                          random.randrange(1, (window_y // 10)) * 10]

    fruit_spawn = True
    game_window.fill(black)

    for pos in snake_body:
        pygame.draw.rect(game_window, snake_color,
                         pygame.Rect(pos[0], pos[1], 10, 10))
    pygame.draw.rect(game_window, red, pygame.Rect(fruit_position[0], fruit_position[1], 10, 10))

    # Second snake body growing mechanism
    snake2_body.insert(0, list(snake2_position))
    if snake2_position[0] == fruit_position[0] and snake2_position[1] == fruit_position[1]:
        score += 10
        snake2_speed += 1
        fruit_spawn = False
    else:
        snake2_body.pop()

    # Draw the second snake on the game window
    for pos in snake2_body:
        pygame.draw.rect(game_window, red, pygame.Rect(pos[0], pos[1], 10, 10))



    # Game Over conditions
    if snake_position[0] < 0 or snake_position[0] > window_x - 10:
        game_over()
    if snake_position[1] < 0 or snake_position[1] > window_y - 10:
        game_over()

    # Game Over conditions
    if snake2_position[0] < 0 or snake2_position[0] > window_x - 10:
        game_over()
    if snake2_position[1] < 0 or snake2_position[1] > window_y - 10:
        game_over()


    # Touching the snake body
    for block in snake_body[1:]:
        if snake_position[0] == block[0] and snake_position[1] == block[1]:
            game_over()

    # displaying score continuously
    show_score(1, yellow, 'times new roman', 20)

    # displaying time continuously
    show_time(yellow, 'times new roman', 20)
    
    # displaying FPS continuously
    show_fps(yellow, 'times new roman', 18)
    
    # displaying credits
    show_credits(yellow, 'times new roman', 18)
    
    # displaying build version
    show_build_version(yellow, 'times new roman', 18)
    
    show_goal(yellow, 'times new roman', 19)

    # Refresh game screen
    pygame.display.update()

    # Frame Per Second /Refresh Rate
    fps.tick(snake_speed)
