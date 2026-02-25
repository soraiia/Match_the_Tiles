import pygame
import sys


BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
LIGHT_GRAY = (211, 211, 211)
DARK_BLUE = (0, 0, 182)
SOFT_YELLOW = (255, 255, 153)


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

background_image = pygame.image.load("image56.jpg")
background_image = pygame.transform.scale(background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))


button_width = 500
button_height = 300
button_x = (SCREEN_WIDTH - button_width) // 2
start_button_rect = pygame.Rect(button_x, 170, button_width, button_height)


arrow_button_size = 60
arrow_button_margin = 20
arrow_button_x = SCREEN_WIDTH - arrow_button_size - arrow_button_margin 
arrow_button_y = SCREEN_HEIGHT - arrow_button_size - arrow_button_margin
arrow_button_rect = pygame.Rect(arrow_button_x, arrow_button_y - arrow_button_size, arrow_button_size, arrow_button_size)


def draw_menu():
    screen.blit(background_image, (0, 0))

    font = pygame.font.Font(None, 72)
    text = font.render("Match the Tiles", True, DARK_BLUE)
    text_rect = text.get_rect(center=(SCREEN_WIDTH//2, 100))
    screen.blit(text, text_rect)

    pygame.draw.rect(screen, SOFT_YELLOW , start_button_rect)
    pygame.draw.rect(screen, BLACK, start_button_rect, 3)
    font = pygame.font.Font(None, 48)
    text = font.render("All levels done!!!", True, BLACK)
    text_rect = text.get_rect(center=start_button_rect.center)
    screen.blit(text, text_rect)

    pygame.draw.polygon(screen, BLACK, [(arrow_button_x + arrow_button_size, arrow_button_y - arrow_button_size/2),(arrow_button_x, arrow_button_y),(arrow_button_x, arrow_button_y - arrow_button_size)])

    pygame.display.flip()

def victory():
    running = True
    while running:
        draw_menu()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                if arrow_button_rect.collidepoint(mouse_pos):
                    running = False
    

    