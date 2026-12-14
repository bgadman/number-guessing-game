import pygame

def draw_credits (screen, mouse_position, back_button, date=''):

    width = screen.get_width()
    height = screen.get_height()
    center = width // 2

    # Create fonts
    font1 = pygame.font.SysFont('Arial', 40, bold=True)
    font2 = pygame.font.SysFont('Arial', 22, bold=True)
    font4 = pygame.font.SysFont('Arial', 18, bold=True)

    # Create title
    title = font1.render('Developer Credits', True, (212, 175, 55))
    screen.blit(title, title.get_rect(center=(center, height * 0.1333)))

    # Create credits list
    credits_list = [
        ('Designed and Developed by', font4, (165, 180, 196), 0.3333),
        ('Broney Gadman', font1, (212, 175, 55), 0.4),
        ('Built with Python & Pygame', font2, (255, 255, 255), 0.5333),
        (date, font4, (165, 180, 196), 0.6),
        ('Thank you for playing!', font4, (165, 180, 196), 0.7333)
    ]

    for name, text_font, color, y in credits_list:
        text = text_font.render(name, True, color)
        screen.blit(text, text.get_rect(center=(center, height * y)))

    # Create divider
    pygame.draw.line(
        screen,
        (212, 175, 55),
        (center - 150, height * 0.4667),
        (center + 150, height * 0.4667), 1
    )

    # Create back button
    back_color = (100, 116, 139)

    if back_button.collidepoint(mouse_position):
        back_color = (148, 163, 184)

    pygame.draw.rect(screen, back_color, back_button, border_radius=10)

    back_text = font2.render('Back', True, (20, 40, 56))
    screen.blit(back_text, back_text.get_rect(center=back_button.center))

