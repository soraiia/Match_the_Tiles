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


def draw_menu3(count, time):
    screen.blit(background_image, (0, 0))

    # Title
    font_title = pygame.font.Font(None, 72)
    text_title = font_title.render("Match the Tiles", True, DARK_BLUE)
    text_rect_title = text_title.get_rect(center=(SCREEN_WIDTH//2, 100))
    screen.blit(text_title, text_rect_title)

    pygame.draw.rect(screen, SOFT_YELLOW , start_button_rect)
    pygame.draw.rect(screen, BLACK, start_button_rect, 3)
    
    # Text
    font_text = pygame.font.Font(None, 36)
    text = "All pieces are in target locations!"
    text_surface = font_text.render(text, True, BLACK)
    text_rect = text_surface.get_rect(center=(SCREEN_WIDTH//2, start_button_rect.center[1] - 40))
    screen.blit(text_surface, text_rect)

    text = "Number of movements to solution: {}".format(count)
    text_surface = font_text.render(text, True, BLACK)
    text_rect = text_surface.get_rect(center=(SCREEN_WIDTH//2, start_button_rect.center[1]))
    screen.blit(text_surface, text_rect)

    text = "Time: {} seconds".format(time)
    text_surface = font_text.render(text, True, BLACK)
    text_rect = text_surface.get_rect(center=(SCREEN_WIDTH//2, start_button_rect.center[1] + 40))
    screen.blit(text_surface, text_rect)

    pygame.draw.polygon(screen, BLACK, [(arrow_button_x + arrow_button_size, arrow_button_y - arrow_button_size/2),(arrow_button_x, arrow_button_y),(arrow_button_x, arrow_button_y - arrow_button_size)])

    pygame.display.flip()



def menu3(count, time):
    running = True
    while running:
        draw_menu3(count, time)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                if arrow_button_rect.collidepoint(mouse_pos):
                    running = False

                






