import pygame
import bird as Bird
import pipe as Pipe
import button as Button
import sys
import os
import sqlite3
import databasemanager

pygame.init()

WIDTH, HEIGHT = 1000, 800
MENU = 0
PLAYING = 1
GAME_OVER = 2
PIPE_FREQUENCY = 2000

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."),relative_path)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
running = True
background = pygame.image.load(resource_path("background.png"))
background = pygame.transform.scale(background, (WIDTH, HEIGHT))
clock = pygame.time.Clock()
db_manager = databasemanager.DatabaseManager("game_database.db")
records = db_manager.get_top_3_records()
print(records)

def get_record_from_records(pos):
    try:
        return records[pos]
    except:
        return 0

def main():
    bird = Bird.Bird()
    pipes = []
    score = 0
    font = pygame.font.SysFont(None, 36)
    running = True
    last_pipe = pygame.time.get_ticks()
    game_state = MENU
    start_button = Button.Button(WIDTH/2 - 100, HEIGHT/2 - 40, 80, 200, (0, 200, 0), "Start", (0, 0, 0))
    restart_button = Button.Button(WIDTH/2 - 100, HEIGHT/2 - 40, 80, 200, (255, 200, 0), "Restart", (0, 0, 0))
    exit_button = Button.Button(WIDTH/2 - 100, HEIGHT/2 + 80, 80, 200, (200, 0, 0), "Exit", (0, 0, 0))
    high_score_font = pygame.font.SysFont(None, 72)
    score_line_one = high_score_font.render(f"Top 3 Scores:", True, (0,0,0))
    score_line_two = high_score_font.render(f"{get_record_from_records(0)}", True, (0,0,0))
    score_line_three = high_score_font.render(f"{get_record_from_records(1)}", True, (0,0,0))
    score_line_four = high_score_font.render(f"{get_record_from_records(2)}", True, (0,0,0))

    while running:
        clock.tick(60)
        screen.blit(background, (0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                if game_state == MENU and start_button.is_clicked(pos):
                    game_state = PLAYING
                    bird = Bird.Bird()
                    pipes = []
                    score = 0
                    last_pipe = pygame.time.get_ticks()
                if game_state == GAME_OVER and restart_button.is_clicked(pos):
                    game_state = PLAYING
                    bird = Bird.Bird()
                    pipes = []
                    score = 0
                    last_pipe = pygame.time.get_ticks()
                if game_state == MENU and exit_button.is_clicked(pos):
                    running = False
                if game_state == GAME_OVER and exit_button.is_clicked(pos):
                    running = False

        if game_state == PLAYING:

            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE]:
                bird.jump()

            bird.update()
            time_now = pygame.time.get_ticks()

            if time_now - last_pipe > PIPE_FREQUENCY:
                pipes.append(Pipe.Pipe())
                last_pipe = time_now

            for pipe in pipes:
                pipe.update()
                if pipe.collide(bird):
                    game_state = GAME_OVER
                    db_manager.add_record(score)
                if pipe.x + 50 < bird.x and not pipe.passed:
                    pipe.passed = True
                    score += 1

            pipes = [pipe for pipe in pipes if pipe.x > 0]

            if bird.y > HEIGHT or bird.y < 0:
                game_state = GAME_OVER
                db_manager.add_record(score)

            # # bird.draw(screen)
            # rotated_bird = bird.get_rotated_image()
            # new_bird_rect = rotated_bird.get_rect(center = (bird.x, int(bird.y)))
            # screen.blit(rotated_bird, new_bird_rect)
            # print(f"x = {bird.x}, y = {bird.y}")
            # for pipe in pipes:
            #     pipe.draw(screen)

            # score_text = font.render(f"{score}", True, (0,0,0))
            # screen.blit(score_text, (490, 10))

        if game_state == MENU:
            start_button.draw(screen)
            exit_button.draw(screen)
            screen.blit(score_line_one, (40, 50))
            screen.blit(score_line_two, (40, 90))
            screen.blit(score_line_three, (40, 130))
            screen.blit(score_line_four, (40, 170))
        
        elif game_state == GAME_OVER:
            records = db_manager.get_top_3_records()
            screen.blit(score_line_one, (40, 50))
            screen.blit(score_line_two, (40, 90))
            screen.blit(score_line_three, (40, 130))
            screen.blit(score_line_four, (40, 170))
            restart_button.draw(screen)
            game_over_font = pygame.font.SysFont(None, 60)
            game_over_line_one = game_over_font.render(f"Game Over!", True, (0,0,0))
            game_over_line_two = game_over_font.render(f"Score: {score}", True, (0,0,0))
            screen.blit(game_over_line_one, (380, 200))
            screen.blit(game_over_line_two, (415, 240))
            exit_button.draw(screen)

        else:
           # bird.draw(screen)
            rotated_bird = bird.get_rotated_image()
            new_bird_rect = rotated_bird.get_rect(center = (bird.x, int(bird.y)))
            screen.blit(rotated_bird, new_bird_rect)
            print(f"x = {bird.x}, y = {bird.y}")
            for pipe in pipes:
                pipe.draw(screen)

            score_text = font.render(f"{score}", True, (0,0,0))
            screen.blit(score_text, (490, 10)) 

        pygame.display.update()
            
main()