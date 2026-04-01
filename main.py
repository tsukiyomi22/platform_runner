import pygame
from sys import exit
from random import randint, choice


def display_score():
    #current_time = int(pygame.time.get_ticks() / 1000) - start_time  # get the current time in seconds, pygame.time.get_ticks() returns the number of milliseconds since pygame.init() was called, we divide by 1000 to convert to seconds, and we subtract the start time to get the elapsed time
    current_time = int(pygame.time.get_ticks() / 1000 - start_time)  # get the current time in seconds, we will display the score in seconds for more precision
    score_surface = test_font.render(f'Score: {current_time}', False, (64, 64, 64))  # render the score text with the test_font, False means no anti-aliasing, (64, 64, 64) is the color of the text in RGB
    score_rect = score_surface.get_rect(center=(400, 50)) 
    screen.blit(score_surface, score_rect)
    return current_time

def obstacle_movement(obstacle_list):
    if obstacle_list:
        for obstacle_rect in obstacle_list:
            obstacle_rect.x -= 4  # move the obstacle to the left by 4 pixels
            if obstacle_rect.right < 0:  # check if the obstacle has moved off the screen
                obstacle_list.remove(obstacle_rect)  # remove the obstacle from the list if it has moved off the screen

            if obstacle_rect.bottom == 300:  # check if the obstacle is a snail (on the ground)
                screen.blit(snail_surface, obstacle_rect)  # draw the snail obstacle on the screen at its current position
            else:  # if the obstacle is not on the ground, it must be a fly
                screen.blit(fly_surface, obstacle_rect)  # draw the fly obstacle on the screen at its current position
        return obstacle_list
    else:
        return []  # if the obstacle list is empty, return an empty list

def collisions(player, obstacles):
    if obstacles:
        for obstacle_rect in obstacles:
            if player.colliderect(obstacle_rect):  # check for collision between player and obstacle, returns True if they collide, False otherwise
                return False  # return False if there is a collision
    return True  # return True if there are no collisions

def player_animation():
    global player_surface, player_index
    if player_rect.bottom < 300:  # check if the player is in the air, if it is, set the player surface to the jump image
        player_surface = player_jump
    else:  # if the player is on the ground, animate the walking by cycling through the walking images
        player_index += 0.1  # increment the player index by a small amount to control the animation speed
        if player_index >= len(player_walk):  # reset the player index if it exceeds the number of walking images
            player_index = 0
        player_surface = player_walk[int(player_index)]  # set the player surface to the current walking image based on the player index


pygame.init()
width, height = 800, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Runner")
clock = pygame.time.Clock()
test_font = pygame.font.Font('font/Pixeltype.ttf', 50)
game_active = False
start_time = 0
score = 0

sky_surface = pygame.image.load('graphics/Sky.png').convert() 
ground_surface = pygame.image.load('graphics/ground.png').convert()

score_surface = test_font.render('My game', False, (64, 64, 64))  # render the text 'My game' with the test_font, False means no anti-aliasing, (64, 64, 64) is the color of the text in RGB
score_rect = score_surface.get_rect(center=(400, 50)) 

# Obstacle
#Snail
snail_frame_1 = pygame.image.load('graphics/snail/snail1.png').convert_alpha()
snail_frame_2 = pygame.image.load('graphics/snail/snail2.png').convert_alpha()
snail_frames = [snail_frame_1, snail_frame_2] 
snail_fame_index = 0
snail_surface = snail_frames[snail_fame_index]  # start with the first snail frame as the snail surface

#Fly
fly_frame_1 = pygame.image.load('graphics/fly/fly1.png').convert_alpha()
fly_frame_2 = pygame.image.load('graphics/fly/fly2.png').convert_alpha()
fly_frames = [fly_frame_1, fly_frame_2]  # create a list of the fly frames to animate the fly
fly_frame_index = 0
fluy_surface = fly_frames[fly_frame_index]  # start with the first fly frame as the fly surface


obstacle_rect_list = []  # create an empty list to store the rectangles of the obstacles, we will add new rectangles to this list when we create new obstacles


player_walk_1 = pygame.image.load('graphics/Player/player_walk_1.png').convert_alpha()
player_walk_2 = pygame.image.load('graphics/Player/player_walk_2.png').convert_alpha()
player_walk = [player_walk_1, player_walk_2]  # create a list of the player walking images to animate the player
player_index = 0
player_jump = pygame.image.load('graphics/Player/jump.png').convert_alpha()
player_surface = player_walk[player_index]  # start with the first walking image as the player surface
player_rect = player_surface.get_rect(midbottom=(80, 300))

#Intro Screen
player_stand = pygame.image.load('graphics/Player/player_stand.png').convert_alpha()
#player_stand = pygame.transform.scale(player_stand, (200, 400))
#player_stand = pygame.transform.scale2x(player_stand)
player_stand = pygame.transform.rotozoom(player_stand, 2, 2)  # scale the player standing image by a factor of 2, rotozoom allows us to rotate and scale the image at the same time, we set the rotation to 0 because we don't want to rotate the image
player_stand_rect = player_stand.get_rect(center=(400, 200))
player_gravity = 0

game_name = test_font.render('Pixel Runner', False, (111, 196, 169))  # render the game name text with the test_font, False means no anti-aliasing, (111, 196, 169) is the color of the text in RGB
game_name_rect = game_name.get_rect(center=(400, 80))

game_message = test_font.render('Press space to run', False, (111, 196, 169))  # render the game message text with the test_font, False means no anti-aliasing, (111, 196, 169) is the color of the text in RGB
game_message_rect = game_message.get_rect(center=(400, 350))


# Timer
obstacle_timer = pygame.USEREVENT + 1  # create a custom event for the obstacle timer, we add 1 to pygame.USEREVENT to get a unique event ID
pygame.time.set_timer(obstacle_timer, 1400)  # set the obstacle timer

snail_animation_timer = pygame.USEREVENT + 2  # create a custom event for the snail animation timer
pygame.time.set_timer(snail_animation_timer, 500)  # set the snail animation timer

fly_animation_timer = pygame.USEREVENT + 3  # create a custom event for the fly animation timer
pygame.time.set_timer(fly_animation_timer, 500)  # set the fly animation timer




#game loop
#running = True
while True:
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
                player_rect.midbottom = (80, 300)  # reset the player position
                player_gravity = 0  # reset the player gravity
                start_time = int(pygame.time.get_ticks() / 1000)  # reset the start time to the current time in seconds
        if game_active: 
            if event.type == obstacle_timer:  # check if the obstacle timer event is triggered and the game is active
                if randint(0, 2):  # randomly decide whether to create a snail or a fly obstacle, we use randint to generate a random integer between 0 and 1, if it is 0 we create a snail, if it is 1 we create a fly
                    obstacle_rect_list.append(snail_surface.get_rect(midbottom=(randint(800, 1100), 300)))  # create a new snail rectangle and add it to the list of obstacle rectangles, we set the midbottom of the rectangle to (800, 300) to start it at the right edge of the screen and on the ground
                else:
                    obstacle_rect_list.append(fly_surface.get_rect(midbottom=(randint(800, 1100), 210)))  # create a new fly rectangle and add it to the list of obstacle rectangles, we set the midbottom of the rectangle to (800, 250) to start it at the right edge of the screen and in the air
                #print('timer')  # we can add code here to create a new obstacle, for example by creating a new snail and adding it to a list of obstacles   
            if event.type == snail_animation_timer:  # check if the snail animation timer event is triggered and the game is active
                if snail_fame_index == 0:  # toggle the snail frame index between 0 and 1 to animate the snail
                    snail_fame_index = 1
                else:
                    snail_fame_index = 0
                snail_surface = snail_frames[snail_fame_index]  # update the snail surface to the current frame based on the snail frame index
            if event.type == fly_animation_timer:  # check if the fly animation timer event is triggered and the game is active
                if fly_frame_index == 0:  # toggle the fly frame index between 0 and 1 to animate the fly
                    fly_frame_index = 1
                else:
                    fly_frame_index = 0
                fly_surface = fly_frames[fly_frame_index]  # update the fly surface to the current frame based on the fly frame index

    if game_active:

        # draw all our elements, blit means block image transfer, it draws the surface on the screen at the given coordinates
        # 0, 0 is the top left corner of the screen
        screen.blit(sky_surface, (0, 0))
        screen.blit(ground_surface, (0, 300))

        ##pygame.draw.rect(screen, 'Pink3', score_rect, 6)  # draw a pink rectangle behind the score text, score_rect is the rectangle that defines the position and size of the score text
        ##pygame.draw.rect(screen, 'Pink', score_rect) 
        #pygame.draw.ellipse(screen, 'Yellow', score_rect.inflate(20, 20), 5)  # draw a yellow ellipse around the score text, inflate increases the size of the rectangle by the given amount (20 pixels in this case) in both width and height, 5 is the thickness of the ellipse border
        #pygame.draw.line(screen, 'Blue', (score_rect.left, score_rect.top), (score_rect.right, score_rect.bottom), 5)  # draw a blue line from the top left corner of the score rectangle to the bottom right corner, 5 is the thickness of the line
        ##screen.blit(score_surface, score_rect)

        score = display_score()  # call the display_score function to display the score on the screen

        # ENEMY

        #snail_rect.x -= 4
        #if snail_rect.right < 0:  # reset the snail position when it goes off screen
        #    snail_rect.left = 800
        #screen.blit(snail_surface, snail_rect)
        
        # PLAYER

        #player_rect.left += 1  # player doesn't move yet, but we can update the position here if we want to
        player_gravity += .3  # add gravity to the player, we will set the player gravity to a negative value when the player jumps, and we will add gravity to the player in the game loop to make it fall back down 
        player_rect.y += player_gravity
        if player_rect.bottom >= 300:  # check if the player is on the ground, if it is, set the bottom of the player rectangle to 300 and reset the gravityo
            player_rect.bottom = 300
            player_gravity = 0
        player_animation()  # call the player_animation function to update the player surface based on whether the player is in the air or on the ground, and to animate the walking when the player is on the ground
        screen.blit(player_surface, player_rect)


        #Obstacle Movement
        obstacle_rect_list = obstacle_movement(obstacle_rect_list)  # call the obstacle_movement function to move the obstacles, we will define this function later



        # COLLISIONS

        game_active = collisions(player_rect, obstacle_rect_list)  # call the collisions function to check for collisions between the player and the obstacles, we will define this function later, it returns False if there is a collision and True if there are no collisions

        #if snail_rect.colliderect(player_rect):  # check for collision between snail and player, returns True if they collide, False otherwise
        #    game_active = False  # set the game active to False to end the game loop

    else:
        screen.fill((94, 129, 162))  # fill the screen with a color when the game is not active
        screen.blit(player_stand, player_stand_rect)  # draw the player standing on the intro screen
        screen.blit(game_name, game_name_rect)  # draw the game name on the intro screen
        screen.blit(game_message, game_message_rect)  # draw the game message on the intro screen
        obstacle_rect_list.clear()  # clear the list of obstacle rectangles when the game is not active to reset the obstacles for the next game

        score_message = test_font.render(f'Game Over! Your score: {score}', False, (111, 196, 169))  # render the text 'Game Over' with the test_font, False means no anti-aliasing, (111, 196, 169) is the color of the text in RGB
        score_message_rect = score_message.get_rect(center=(400, 50)) 

        if score == 0:  # if the score is 0, display a different message
            screen.blit(game_message, game_message_rect)  # draw the game message on the intro screen
        else:
            screen.blit(score_message, score_message_rect)


    #Player Inputs (Keyboard and Mouse Method 1)
    #keys = pygame.key.get_pressed()  # get the state of all keyboard buttons, returns a list of boolean values where each value is True if the button is pressed and False if it is not
    #keys[pygame.K_SPACE]  # check if the space bar is pressed, returns True if it is, False otherwise
    
    
    #collision = player_rect.colliderect(snail_rect)  # check for collision between player and snail, returns True if they collide, False otherwise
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
