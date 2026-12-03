
import pygame
import sys

# Initialise Pygame
pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Traffic Dodger - Testing Menu")

# Colours
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY = (100, 100, 100)
BLUE = (50, 100, 200)
DARK_BLUE = (30, 60, 130)
PINK = (255, 100, 150)

# Font
font = pygame.font.Font(None, 40)

# Button settings
button_width = 250
button_height = 60
button_x = (WIDTH - button_width) // 2 

buttons = {
    "Play": pygame.Rect(button_x, 150, button_width, button_height),
    "Difficulty": pygame.Rect(button_x, 230, button_width, button_height),
    "Garage": pygame.Rect(button_x, 310, button_width, button_height),
    "Exit": pygame.Rect(button_x, 390, button_width, button_height)
}

# Message displayed after clicking
message = "Select an option"


def draw_button(text, rect):
    mouse_pos = pygame.mouse.get_pos()

    # Change colour when hovering
    if rect.collidepoint(mouse_pos):
        colour = DARK_BLUE
    else:
        colour = BLUE

    pygame.draw.rect(screen, colour, rect, border_radius=10)

    text_surface = font.render(text, True, WHITE)
    text_rect = text_surface.get_rect(center=rect.center)

    screen.blit(text_surface, text_rect)


# Main program loop
running = True

while running:

    screen.fill(PINK)

    # Display title
    title = font.render("Traffic Dodger", True, WHITE)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 70)))

    # Display message
    message_surface = font.render(message, True, WHITE)
    screen.blit(
        message_surface,
        message_surface.get_rect(center=(WIDTH // 2, 500))
    )

    # Draw buttons
    for button_name, button_rect in buttons.items():
        draw_button(button_name, button_rect)

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:

                for button_name, button_rect in buttons.items():

                    if button_rect.collidepoint(event.pos):

                        if button_name == "Play":
                            message = "Play button test"

                        elif button_name == "Difficulty":
                            message = "Difficulty button test"

                        elif button_name == "Garage":
                            message = "Garage button test"

                        elif button_name == "Exit":
                            running = False

    pygame.display.update()

pygame.quit()
sys.exit()
