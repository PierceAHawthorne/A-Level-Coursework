
import pygame
import sys

# Initialise Pygame
pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Traffic Dodger")

# Colours
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (50, 100, 200)
DARK_BLUE = (30, 60, 130)
GREY = (100, 100, 100)
GREEN = (50, 160, 80)

# Fonts
font = pygame.font.Font(None, 40)
title_font = pygame.font.Font(None, 65)
small_font = pygame.font.Font(None, 30)

# Current screen
current_screen = "menu"

# Selected difficulty
difficulty = "Medium"

# Button dimensions
button_width = 250
button_height = 55
button_x = (WIDTH - button_width) // 2

# Main menu buttons
menu_buttons = {
    "Play": pygame.Rect(button_x, 135, button_width, button_height),
    "Leaderboard": pygame.Rect(button_x, 205, button_width, button_height),
    "Difficulty": pygame.Rect(button_x, 275, button_width, button_height),
    "Garage": pygame.Rect(button_x, 345, button_width, button_height),
    "Instructions": pygame.Rect(button_x, 415, button_width, button_height),
    "Exit": pygame.Rect(button_x, 485, button_width, button_height)
}

# Difficulty buttons
difficulty_buttons = {
    "Easy": pygame.Rect(100, 260, 180, 70),
    "Medium": pygame.Rect(310, 260, 180, 70),
    "Hard": pygame.Rect(520, 260, 180, 70)
}

# Back button
back_button = pygame.Rect(275, 470, 250, 55)


# Draw buttons
def draw_button(text, rect, colour=BLUE):

    mouse_pos = pygame.mouse.get_pos()

    if rect.collidepoint(mouse_pos):
        button_colour = DARK_BLUE
    else:
        button_colour = colour

    pygame.draw.rect(screen, button_colour, rect, border_radius=10)

    text_surface = font.render(text, True, WHITE)
    text_rect = text_surface.get_rect(center=rect.center)

    screen.blit(text_surface, text_rect)


# Display centred text
def draw_text(text, font_type, colour, y):

    text_surface = font_type.render(text, True, colour)
    text_rect = text_surface.get_rect(center=(WIDTH // 2, y))

    screen.blit(text_surface, text_rect)


# Main program loop
running = True

while running:

    screen.fill(BLACK)

    # ---------------- MAIN MENU ----------------

    if current_screen == "menu":

        draw_text("TRAFFIC DODGER", title_font, WHITE, 65)

        draw_text(
            "Selected difficulty: " + difficulty,
            small_font, WHITE, 105
        )

        for name, rect in menu_buttons.items():
            draw_button(name, rect)

    #---------------- LEADERBOARD SCREEN ----------------
    if current_screen == "leaderboard":

        draw_text("LEADERBOARD", title_font, WHITE, 150)

        draw_text(
            "Leaderboard coming soon!",
            small_font, WHITE, 280
        )

        draw_button("Back to Menu", back_button)

    # ---------------- PLAY SCREEN ----------------

    elif current_screen == "play":

        draw_text("GAME SCREEN", title_font, WHITE, 130)

        draw_text(
            "Game starting soon!",
            font, WHITE, 250
        )

        draw_text(
            "This is where the actual game will run.",
            small_font, WHITE, 310
        )

        draw_text(
            "Difficulty: " + difficulty,
            small_font, WHITE, 370
        )

        draw_button("Back to Menu", back_button)

    # ---------------- DIFFICULTY SCREEN ----------------

    elif current_screen == "difficulty":

        draw_text("SELECT DIFFICULTY", title_font, WHITE, 150)

        draw_text(
            "Current difficulty: " + difficulty,
            font, WHITE, 210
        )

        for name, rect in difficulty_buttons.items():

            if name == difficulty:
                draw_button(name, rect, GREEN)
            else:
                draw_button(name, rect)

        draw_button("Back to Menu", back_button)

    # ---------------- GARAGE SCREEN ----------------

    elif current_screen == "garage":

        draw_text("GARAGE", title_font, WHITE, 150)

        draw_text(
            "Garage test - Car customisation coming soon!",
            small_font, WHITE, 280
        )

        draw_button("Back to Menu", back_button)

    # ---------------- INSTRUCTIONS SCREEN ----------------

    elif current_screen == "instructions":

        draw_text("HOW TO PLAY", title_font, WHITE, 100)

        instructions = [
            "Use the arrow keys to control your car.",
            "Avoid other vehicles on the road.",
            "Survive for as long as possible.",
            "Earn points by avoiding traffic.",
            "Choose a difficulty to change the challenge."
        ]

        for i, instruction in enumerate(instructions):

            draw_text(
                instruction,
                small_font,
                WHITE,
                190 + (i * 50)
            )

        draw_button("Back to Menu", back_button)

    # ---------------- EVENT HANDLING ----------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                mouse_pos = event.pos

                # Main menu
                if current_screen == "menu":

                    for name, rect in menu_buttons.items():

                        if rect.collidepoint(mouse_pos):

                            if name == "Play":
                                current_screen = "play"

                            elif name == "Leaderboard":
                                current_screen = "leaderboard"

                            elif name == "Difficulty":
                                current_screen = "difficulty"

                            elif name == "Garage":
                                current_screen = "garage"

                            elif name == "Instructions":
                                current_screen = "instructions"

                            elif name == "Exit":
                                running = False

                # Difficulty screen
                elif current_screen == "difficulty":

                    for name, rect in difficulty_buttons.items():

                        if rect.collidepoint(mouse_pos):
                            difficulty = name

                    if back_button.collidepoint(mouse_pos):
                        current_screen = "menu"

                # Other screens
                elif current_screen in [
                    "play", "garage", "instructions", "leaderboard"
                ]:

                    if back_button.collidepoint(mouse_pos):
                        current_screen = "menu"

    pygame.display.update()

pygame.quit()
sys.exit()
