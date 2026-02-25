import pygame
import sys
from difficulty import *


BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
LIGHT_GRAY = (211, 211, 211)
DARK_BLUE = (0, 0, 182)

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Match the Tiles")

background_image = pygame.image.load("image56.jpg")
background_image = pygame.transform.scale(background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

# Buttons
button_width = 300
button_height = 80
button_x = (SCREEN_WIDTH - button_width) // 2
start_button_rect = pygame.Rect(button_x, 250, button_width, button_height)
quit_button_rect = pygame.Rect(button_x, 350, button_width, button_height)


def draw_menu():
    screen.blit(background_image, (0, 0))

    font = pygame.font.Font(None, 72)
    text = font.render("Match the Tiles", True, DARK_BLUE)
    text_rect = text.get_rect(center=(SCREEN_WIDTH//2, 100))
    screen.blit(text, text_rect)

    pygame.draw.rect(screen, LIGHT_GRAY, start_button_rect)
    pygame.draw.rect(screen, BLACK, start_button_rect, 3)
    font = pygame.font.Font(None, 48)
    text = font.render("Start Game", True, BLACK)
    text_rect = text.get_rect(center=start_button_rect.center)
    screen.blit(text, text_rect)

    pygame.draw.rect(screen, LIGHT_GRAY, quit_button_rect)
    pygame.draw.rect(screen, BLACK, quit_button_rect, 3)
    text = font.render("Quit", True, BLACK)
    text_rect = text.get_rect(center=quit_button_rect.center)
    screen.blit(text, text_rect)

    pygame.display.flip()


def menu():
    pygame.init()
    running = True
    draw_menu()
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                if start_button_rect.collidepoint(mouse_pos):
                    menu2()
                elif quit_button_rect.collidepoint(mouse_pos):
                    running = False


    pygame.quit()
    sys.exit()

menu()
