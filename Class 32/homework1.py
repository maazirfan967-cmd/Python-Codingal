import math
import random
import pygame
pygame.init()
screen = pygame.display.set_mode((800, 500))
pygame.display.set_caption("Add more Sprites")
background = pygame.image.load("C:/Users/ersab/Downloads/space_game.png")
background = pygame.transform.scale(background, (800, 500))
playerImg = pygame.image.load("C:/Users/ersab/Downloads/space_gun.png")
playerImg = pygame.transform.scale(playerImg, (64, 64))
enemyImg = pygame.image.load("C:/Users/ersab/Downloads/Space_enemy.png")
enemyImg = pygame.transform.scale(enemyImg, (64, 64))
font = pygame.font.Font("freesansbold.ttf", 32)
playerX = 370
playerY = 380
playerX_change = 0
playerY_change = 0
score = 0
num_of_enemies = 7
enemy_x = []
enemy_y = []
for i in range(num_of_enemies):
    enemy_x.append(random.randint(0, 736))
    enemy_y.append(random.randint(50, 400))
def isCollision(x1, y1, x2, y2):
    distance = math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
    return distance < 40
running = True
while running:
    screen.blit(background, (0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -5
            if event.key == pygame.K_RIGHT:
                playerX_change = 5
            if event.key == pygame.K_UP:
                playerY_change = -5
            if event.key == pygame.K_DOWN:
                playerY_change = 5
        if event.type == pygame.KEYUP:
            playerX_change = 0
            playerY_change = 0
    playerX += playerX_change
    playerY += playerY_change
    playerX = max(0, min(playerX, 736))
    playerY = max(0, min(playerY, 436))
    for i in range(num_of_enemies):
        if isCollision(playerX, playerY, enemy_x[i], enemy_y[i]):
            score += 1
            enemy_x[i] = random.randint(0, 736)
            enemy_y[i] = random.randint(50, 400)
        screen.blit(enemyImg, (enemy_x[i], enemy_y[i]))
    screen.blit(playerImg, (playerX, playerY))
    screen.blit(font.render("Score : " + str(score), True, (255, 255, 255)),(10, 10))
    pygame.display.update()
pygame.quit()