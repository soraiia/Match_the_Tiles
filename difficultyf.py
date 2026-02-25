import pygame
import sys
from main import *
from games import *
from victory import *



BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (192, 192, 192)
LIGHT_GRAY = (211, 211, 211)
BLUE = (106, 159, 181)
DARK_BLUE = (0,0,182)


background_image = pygame.image.load("image56.jpg")
background_image = pygame.transform.scale(background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

button_width = 300
button_height = 80
button_x = (SCREEN_WIDTH - button_width) // 2
normal_button_rect = pygame.Rect(button_x, 250, button_width, button_height)
advanced_button_rect = pygame.Rect(button_x, 350, button_width, button_height)

def draw_menu2():
    screen.blit(background_image, (0, 0))

    font = pygame.font.Font(None, 72)
    text = font.render("Match the Tiles", True, DARK_BLUE)
    text_rect = text.get_rect(center=(SCREEN_WIDTH//2, 100))
    screen.blit(text, text_rect)

    pygame.draw.rect(screen, LIGHT_GRAY, normal_button_rect)
    pygame.draw.rect(screen, BLACK, normal_button_rect, 3)
    font = pygame.font.Font(None, 48)
    text = font.render("Normal", True, BLACK)
    text_rect = text.get_rect(center=normal_button_rect.center)
    screen.blit(text, text_rect)

    pygame.draw.rect(screen, LIGHT_GRAY, advanced_button_rect)
    pygame.draw.rect(screen, BLACK, advanced_button_rect, 3)
    text = font.render("Advanced", True, BLACK)
    text_rect = text.get_rect(center=advanced_button_rect.center)
    screen.blit(text, text_rect)


    pygame.display.flip()


def menu2():
    while True:
        draw_menu2()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if normal_button_rect.collidepoint(event.pos):          
                    for board,targets in games_normal[::2]:
                        run_game(Board(board,targets))
                    victory()
                elif advanced_button_rect.collidepoint(event.pos):
                    for board,targets in games_advanced[::2]:
                        run_game(Board(board,targets))
                    victory()
                




