# Step 1: Import pygame to build the game, and random to generate random colors, directions, and positions.
import pygame, random
pygame.init()
screen = pygame.display.set_mode((500,500))
SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOR_CHANGE_EVENT = pygame.USEREVENT + 2
b_green = pygame.Color("green")
b_blue = pygame.Color("blue")
b_red = pygame.Color("red")
b_yellow = pygame.Color("yellow")
s_magenta = pygame.Color("magenta")
s_gold = pygame.Color("gold")
s_purple = pygame.Color("purple")
s_black = pygame.Color("black")
class Sprite(pygame.sprite.Sprite):
    def __init__(self,color,width,height):
        super().__init__()
        self.image = pygame.Surface([width,height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1,1]),
                         random.choice([-1,1])]
    def update(self):
        self.rect.move_ip(self.velocity)
        boundary_hit = False
        if self.rect.left<=0 or self.rect.right>=500:
            self.velocity[0]=-self.velocity[0]
            boundary_hit = True
        if self.rect.top<=0 or self.rect.bottom>=500:
            self.velocity[1]=-self.velocity[1]
            boundary_hit = True 
        if boundary_hit:
            pygame.event.post(pygame.event.Event(SPRITE_COLOR_CHANGE_EVENT))
            pygame.event.post(pygame.event.Event(BACKGROUND_COLOR_CHANGE_EVENT))
    def change_color(self):
        self.image.fill(random.choice([s_black,s_gold,s_magenta,s_purple]))
def background_color():
    global color
    color = random.choice([b_blue,b_green,b_red,b_yellow])
all_sprite_group = pygame.sprite.Group()
obj1 = Sprite(b_blue,50,50)
obj1.rect.x = random.randint(0,300)
obj1.rect.y = random.randint(0,300)
all_sprite_group.add(obj1)
color = b_blue
screen.fill(color)
running = True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running = False
        elif event.type==SPRITE_COLOR_CHANGE_EVENT:
            obj1.change_color()
        elif event.type==BACKGROUND_COLOR_CHANGE_EVENT:
            background_color()
    all_sprite_group.update()
    screen.fill(color)
    all_sprite_group.draw(screen)
    pygame.display.flip()
pygame.quit()
# Step 2: Initialize Pygame using pygame.init().

# Step 3: Create two custom event IDs, SPRITE_COLOR_CHANGE_EVENT and BACKGROUND_COLOR_CHANGE_EVENT, using pygame.USEREVENT + 1 and + 2.

# Step 4: Define background colors (BLUE, LIGHTBLUE, DARKBLUE) and sprite colors (YELLOW, MAGENTA, ORANGE, WHITE) using pygame.Color().

# Step 5: Create a Sprite class that inherits from pygame.sprite.Sprite.

# Step 6: In the constructor, call super().__init__(), then create self.image as a Surface, fill it with color, and create self.rect from it.

# Step 7: Give the sprite a random starting velocity using self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])].

# Step 8: Define an update() method that moves the sprite using self.rect.move_ip(self.velocity).

# Step 9: Inside update(), check whether the sprite has touched the left/right or top/bottom edges, and reverse the matching velocity value if so.

# Step 10: If a boundary was touched, post both SPRITE_COLOR_CHANGE_EVENT and BACKGROUND_COLOR_CHANGE_EVENT using pygame.event.post().

# Step 11: Define a change_color() method on the sprite that fills it with a random sprite color, and a change_background_color() function that picks a random background color.

# Step 12: Create a Group with all_sprites_list = pygame.sprite.Group(), create one Sprite named sp1 at a random position, and add it to the group.

# Step 13: Create the game window with set_mode((500, 400)), set its title with set_caption(), and fill it with the initial background color.

# Step 14: Start the main loop, checking pygame.QUIT to exit, and the two elif branches to handle the custom events.

# Step 15: Each pass, update and redraw every sprite in the group using all_sprites_list.update(), screen.fill(), and all_sprites_list.draw(screen), then refresh with flip() and limit speed with clock.tick(240).

# Step 16: When the loop ends, close Pygame using pygame.quit().