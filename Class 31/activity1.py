# Step 1: Import pygame to build the game, and random to place sprites at random positions.
import pygame, random
SCREEN_WIDTH, SCREEN_HEIGHT, MOVEMENT_SPEED, FONT_SIZE = 500,400,7,72
pygame.init()
background = pygame.image.load("C:/Users/ersab/Downloads/game_background.jpg")
background = pygame.transform.scale(background,(500,400))
font = pygame.font.SysFont("Times New Roman", FONT_SIZE)
class Sprite(pygame.sprite.Sprite):
    def __init__(self,color,height,width):
        super().__init__()
        self.image = pygame.Surface([height, width])
        self.image.fill(pygame.Color("yellow"))
        pygame.draw.rect(self.image,color,pygame.Rect(0,0,width,height))
        self.rect = self.image.get_rect()
    def move(self,x,y):
        self.rect.x = max(min(self.rect.x+x,SCREEN_WIDTH-self.rect.width),0)
        self.rect.y = max(min(self.rect.y+y,SCREEN_HEIGHT-self.rect.height),0)
screen = pygame.display.set_mode((500,400))
pygame.display.set_caption("Sprite Game")
all_sprites = pygame.sprite.Group()
sprite1 = Sprite(pygame.Color("green"),40,50)
sprite1.rect.x, sprite1.rect.y = random.randint(0,SCREEN_WIDTH - sprite1.rect.width),random.randint(0,SCREEN_HEIGHT - sprite1.rect.height)
all_sprites.add(sprite1)
sprite2 = Sprite(pygame.Color("red"),40,50)
sprite2.rect.x, sprite2.rect.y = random.randint(0,SCREEN_WIDTH - sprite2.rect.width),random.randint(0,SCREEN_HEIGHT - sprite2.rect.height)
all_sprites.add(sprite2)
running = True
won = False
while running:
    for i in pygame.event.get():
        if i.type == pygame.QUIT or (i.type==pygame.KEYDOWN and i.key==pygame.key_x):
            running = False
    if not won:
        pygame.key.get_pressed()
        
# Step 2: Define constants for SCREEN_WIDTH, SCREEN_HEIGHT, MOVEMENT_SPEED, and FONT_SIZE.

# Step 3: Initialize Pygame using pygame.init().

# Step 4: Load "bg.jpg" and scale it to fill the screen using pygame.image.load() and pygame.transform.scale().

# Step 5: Load a font using pygame.font.SysFont("Times New Roman", FONT_SIZE).

# Step 6: Create a Sprite class that inherits from pygame.sprite.Sprite.

# Step 7: In the constructor, call super().__init__(), fill the sprite's image with dodgerblue, then draw a colored rectangle on top of it using pygame.draw.rect().

# Step 8: Get the sprite's rect from its image using self.image.get_rect().

# Step 9: Define a move() method that updates the sprite's x and y position, using max() and min() to keep it inside the screen.

# Step 10: Create the game window with set_mode(), and set its title with set_caption().

# Step 11: Create a Group with all_sprites = pygame.sprite.Group().

# Step 12: Create sprite1 (black) at a random position, and add it to the group.

# Step 13: Create sprite2 (red) at a random position, and add it to the group.

# Step 14: Set up running and won as True/False control variables, and create a clock.

# Step 15: Start the main loop, checking pygame.QUIT or the X key to exit.

# Step 16: If the game isn't won yet, check the arrow keys with get_pressed(), and move sprite1 using the move() method.

# Step 17: Check for a collision between sprite1 and sprite2 using colliderect() - if they touch, remove sprite2 from the group and set won = True.

# Step 18: Draw the background, then all remaining sprites, onto the screen each frame.

# Step 19: If won, render "You win!" and blit it centered on the screen using get_width() and get_height().

# # Step 20: Update the display with flip(), limit the frame rate with clock.tick(90), and call pygame.quit() once the loop ends.