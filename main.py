import pygame
from sys import exit
from random import randint, choice


def display_score():
    current_time = int(pygame.time.get_ticks() / 1000 - start_time)  
    score_surface = test_font.render(f'Score: {current_time}', False, (64, 64, 64))  
    score_rect = score_surface.get_rect(center=(400, 50)) 
    screen.blit(score_surface, score_rect)
    return current_time

def obstacle_movement(obstacle_list):
    if obstacle_list:
        for obstacle_rect in obstacle_list:
            obstacle_rect.x -= 4  
            if obstacle_rect.right < 0: 
                obstacle_list.remove(obstacle_rect)  
            if obstacle_rect.bottom == 300:  
                screen.blit(snail_surface, obstacle_rect)  
            else:  
                screen.blit(fly_surface, obstacle_rect)  
        return obstacle_list
    else:
        return [] 

def collisions(player, obstacles):
    if obstacles:
        for obstacle_rect in obstacles:
            if player.colliderect(obstacle_rect):  
                return False  
    return True  

def player_animation():
    global player_surface, player_index
    if player_rect.bottom < 300:  
        player_surface = player_jump
    else:  
        player_index += 0.1  
        if player_index >= len(player_walk):  
            player_index = 0
        player_surface = player_walk[int(player_index)]  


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

score_surface = test_font.render('My game', False, (64, 64, 64))  
score_rect = score_surface.get_rect(center=(400, 50)) 

# Obstacle
#Snail
snail_frame_1 = pygame.image.load('graphics/snail/snail1.png').convert_alpha()
snail_frame_2 = pygame.image.load('graphics/snail/snail2.png').convert_alpha()
snail_frames = [snail_frame_1, snail_frame_2] 
snail_fame_index = 0
snail_surface = snail_frames[snail_fame_index]  

#Fly
fly_frame_1 = pygame.image.load('graphics/fly/fly1.png').convert_alpha()
fly_frame_2 = pygame.image.load('graphics/fly/fly2.png').convert_alpha()
fly_frames = [fly_frame_1, fly_frame_2]  
fly_frame_index = 0
fluy_surface = fly_frames[fly_frame_index]  


obstacle_rect_list = []  


player_walk_1 = pygame.image.load('graphics/Player/player_walk_1.png').convert_alpha()
player_walk_2 = pygame.image.load('graphics/Player/player_walk_2.png').convert_alpha()
player_walk = [player_walk_1, player_walk_2]  
player_index = 0
player_jump = pygame.image.load('graphics/Player/jump.png').convert_alpha()
player_surface = player_walk[player_index]  
player_rect = player_surface.get_rect(midbottom=(80, 300))

#Intro Screen
player_stand = pygame.image.load('graphics/Player/player_stand.png').convert_alpha()


player_stand = pygame.transform.rotozoom(player_stand, 2, 2)  
player_stand_rect = player_stand.get_rect(center=(400, 200))
player_gravity = 0

game_name = test_font.render('Pixel Runner', False, (111, 196, 169))  
game_name_rect = game_name.get_rect(center=(400, 80))

game_message = test_font.render('Press space to run', False, (111, 196, 169))  
game_message_rect = game_message.get_rect(center=(400, 350))


# Timer
obstacle_timer = pygame.USEREVENT + 1  
pygame.time.set_timer(obstacle_timer, 1400)  

snail_animation_timer = pygame.USEREVENT + 2  
pygame.time.set_timer(snail_animation_timer, 500)  

fly_animation_timer = pygame.USEREVENT + 3  
pygame.time.set_timer(fly_animation_timer, 500)  

#game loop
#running = True
while True:
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            
            pygame.quit()
            exit()
        if game_active:  
            if event.type == pygame.MOUSEBUTTONDOWN:  
                if player_rect.collidepoint(event.pos):  
                    player_gravity = -10  
            if event.type == pygame.KEYDOWN:  
                if event.key == pygame.K_SPACE and player_rect.bottom >= 300:  
                    player_gravity = -10  
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:  
                game_active = True  
                player_rect.midbottom = (80, 300)  
                player_gravity = 0  
                start_time = int(pygame.time.get_ticks() / 1000)  
        if game_active: 
            if event.type == obstacle_timer:  
                if randint(0, 2):  
                    obstacle_rect_list.append(snail_surface.get_rect(midbottom=(randint(800, 1100), 300)))  
                else:
                    obstacle_rect_list.append(fly_surface.get_rect(midbottom=(randint(800, 1100), 210)))  
                
            if event.type == snail_animation_timer:  
                if snail_fame_index == 0:  
                    snail_fame_index = 1
                else:
                    snail_fame_index = 0
                snail_surface = snail_frames[snail_fame_index]  
            if event.type == fly_animation_timer:  
                if fly_frame_index == 0:  
                    fly_frame_index = 1
                else:
                    fly_frame_index = 0
                fly_surface = fly_frames[fly_frame_index]  

    if game_active:

        screen.blit(sky_surface, (0, 0))
        screen.blit(ground_surface, (0, 300))
        score = display_score()  

        # PLAYER
        
        player_gravity += .3  
        player_rect.y += player_gravity
        if player_rect.bottom >= 300:  
            player_rect.bottom = 300
            player_gravity = 0
        player_animation()  
        screen.blit(player_surface, player_rect)

        #Obstacle Movement
        obstacle_rect_list = obstacle_movement(obstacle_rect_list)  

        # COLLISIONS

        game_active = collisions(player_rect, obstacle_rect_list)  
    else:
        screen.fill((94, 129, 162))  
        screen.blit(player_stand, player_stand_rect)  
        screen.blit(game_name, game_name_rect)  
        screen.blit(game_message, game_message_rect)  
        obstacle_rect_list.clear()  
        score_message = test_font.render(f'Game Over! Your score: {score}', False, (111, 196, 169))  
        score_message_rect = score_message.get_rect(center=(400, 50)) 
        if score == 0:  
            screen.blit(game_message, game_message_rect)  
        else:
            screen.blit(score_message, score_message_rect)

    # update everything
    pygame.display.update()
    clock.tick(60)  # 60 frames per second