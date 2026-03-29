import pygame
from sys import exit

pygame.init()
width, height = 800, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Runner")
clock = pygame.time.Clock()
test_font = pygame.font.Font('font/Pixeltype.ttf', 50)
game_active = True

sky_surface = pygame.image.load('graphics/Sky.png').convert() 
ground_surface = pygame.image.load('graphics/ground.png').convert()

score_surface = test_font.render('My game', False, (64, 64, 64))  # render the text 'My game' with the test_font, False means no anti-aliasing, (64, 64, 64) is the color of the text in RGB
score_rect = score_surface.get_rect(center=(400, 50)) 

snail_surface = pygame.image.load('graphics/snail/snail1.png').convert_alpha()
snail_rect = snail_surface.get_rect(midbottom=(600, 300))

player_surface = pygame.image.load('graphics/Player/player_walk_1.png').convert_alpha()
player_rect = player_surface.get_rect(midbottom=(80, 300))

player_gravity = 0

#game loop
running = True
while running:
    for event in pygame.event.get():
        #event loop, we can add event handling here, for example to quit the game when the user clicks the close button
        if event.type == pygame.QUIT:
            #running = False
            pygame.quit()
            exit()
        
        if game_active:  # only check for player inputs if the game is active
            if event.type == pygame.MOUSEBUTTONDOWN:  # check if a mouse button is pressed down
                print(event.pos)  # print the position of the mouse when it moves, event.pos is a tuple of (x, y) coordinates
                if player_rect.collidepoint(event.pos):  # check if the mouse is over the player rectangle
                    player_gravity = -10  # set the player gravity to a negative value to make the player jump, we will add gravity to the player in the game loop to make it fall back down
                    print('mouse over player') 
            if event.type == pygame.KEYDOWN:  # check if a key is pressed down
                if event.key == pygame.K_SPACE and player_rect.bottom >= 300:  # check if the space bar is pressed
                    player_gravity = -10  # set the player gravity to a negative value to make the player jump, we will add gravity to the player in the game loop to make it fall back down
                    print('jump')
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:  # check if the space bar is pressed to restart the game
                game_active = True  # set the game active to True to restart the game
                snail_rect.left = 800  # reset the snail position
                player_rect.midbottom = (80, 300)  # reset the player position
                player_gravity = 0  # reset the player gravity
            

    if game_active:

        # draw all our elements, blit means block image transfer, it draws the surface on the screen at the given coordinates
        # 0, 0 is the top left corner of the screen
        screen.blit(sky_surface, (0, 0))
        screen.blit(ground_surface, (0, 300))

        pygame.draw.rect(screen, 'Pink3', score_rect, 6)  # draw a pink rectangle behind the score text, score_rect is the rectangle that defines the position and size of the score text
        pygame.draw.rect(screen, 'Pink', score_rect) 
        #pygame.draw.ellipse(screen, 'Yellow', score_rect.inflate(20, 20), 5)  # draw a yellow ellipse around the score text, inflate increases the size of the rectangle by the given amount (20 pixels in this case) in both width and height, 5 is the thickness of the ellipse border
        #pygame.draw.line(screen, 'Blue', (score_rect.left, score_rect.top), (score_rect.right, score_rect.bottom), 5)  # draw a blue line from the top left corner of the score rectangle to the bottom right corner, 5 is the thickness of the line
        screen.blit(score_surface, score_rect)

        # ENEMY

        snail_rect.x -= 4
        if snail_rect.right < 0:  # reset the snail position when it goes off screen
            snail_rect.left = 800
        screen.blit(snail_surface, snail_rect)
        
        # PLAYER

        #player_rect.left += 1  # player doesn't move yet, but we can update the position here if we want to
        player_gravity += 0.3
        player_rect.y += player_gravity
        if player_rect.bottom >= 300:  # check if the player is on the ground, if it is, set the bottom of the player rectangle to 300 and reset the gravityo
            player_rect.bottom = 300
            player_gravity = 0
        screen.blit(player_surface, player_rect)


        # COLLISIONS

        if snail_rect.colliderect(player_rect):  # check for collision between snail and player, returns True if they collide, False otherwise
            game_active = False  # set the game active to False to end the game loop

    else:
        screen.fill((94, 129, 162))  # fill the screen with a color when the game is not active
        score_message = test_font.render('Game Over', False, (111, 196, 169))  # render the text 'Game Over' with the test_font, False means no anti-aliasing, (111, 196, 169) is the color of the text in RGB
        score_message_rect = score_message.get_rect(center=(400, 50)) 
        screen.blit(score_message, score_message_rect)


    #Player Inputs (Keyboard and Mouse Method 1)
    #keys = pygame.key.get_pressed()  # get the state of all keyboard buttons, returns a list of boolean values where each value is True if the button is pressed and False if it is not
    #keys[pygame.K_SPACE]  # check if the space bar is pressed, returns True if it is, False otherwise
    
    
    collision = player_rect.colliderect(snail_rect)  # check for collision between player and snail, returns True if they collide, False otherwise
    #if player_rect.colliderect(snail_rect):
    #    print('collision')
    #player_rect.collidepoint(100, 200)  # check if a point is inside the player rectangle, returns True if it is, False otherwise

    '''
    mouse = pygame.mouse.get_pos()  # get the current position of the mouse
    if player_rect.collidepoint(mouse):  # check if the mouse is over the player rectangle
        #print('mouse over player')
        print(pygame.mouse.get_pressed())  # get the state of the mouse buttons, returns a tuple of three values (left, middle, right) where each value is 1 if the button is pressed and 0 if it is not
        '''



    # update everything
    pygame.display.update()
    clock.tick(60)  # 60 frames per second
