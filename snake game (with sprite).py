import pygame
import random

pygame.init()

screen = pygame.display.set_mode((500,500))

snake = pygame.image.load("snake.gif")
snake_rect = snake.get_rect()
snake_rect.x = 250
snake_rect.y = 250
direction = "left"

body = pygame.image.load("body.gif")
body_rect = body.get_rect()
body_list = []
lenght = 1

apple = pygame.image.load("apple.gif")
apple_rect = apple.get_rect()
apple_rect.x = random.randint(1,450)
apple_rect.y = random.randint(1,450)
apple_spawn = True

clock = pygame.time.Clock()

score = 0
font = pygame.font.SysFont(None,30)

def display_score(score):
    text = font.render("score:"+ str(score),True,(255,255,255))
    text_rect = text.get_rect()
    text_rect.center = (50,25)
    screen.blit(text,text_rect)

run = True
while run:
    screen.fill((0,100,100))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        direction = "up"
    if keys[pygame.K_DOWN]:
        direction = "down"
    if keys[pygame.K_LEFT]:
        direction = "left"
    if keys[pygame.K_RIGHT]:
        direction = "right"

    if direction == "up" :
        snake_rect.y -= 5
    if direction == "down":
        snake_rect.y += 5
    if direction == "left":
        snake_rect.x -= 5
    if direction == "right":
        snake_rect.x += 5



    if pygame.Rect.colliderect(snake_rect,apple_rect):
        score += 1
        apple_spawn = True
        lenght += 5
     
    head = []
    head.append(snake_rect.x)
    head.append(snake_rect.y)
    body_list.append(head)
    if len(body_list) > lenght:
        del body_list[0]

    for x,y in body_list:
        screen.blit(body, (x, y))

    if apple_spawn == True:
        apple_rect.x = random.randint(1,450)
        apple_rect.y = random.randint(1,450)

    apple_spawn = False

    clock.tick(50)

    display_score(score)
    screen.blit(snake, snake_rect)
    screen.blit(apple,apple_rect)

    if head in body_list[:-1]:
        quit()

    pygame.display.update()