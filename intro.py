# Load required libraries
import pygame
import sys

# Create function to load intro
def play_intro(screen):
    # Load logo image
    logo = pygame.image.load('assets/logo.jpeg')

    # Transform size to fit screen
    screen_width, screen_height = screen.get_size()
    logo_width, logo_height = logo.get_size()
    scaling_width = screen_width / logo_width
    scaling_height = screen_height / logo_height

    scale = min(scaling_width, scaling_height) * 0.9

    new_width = int(logo_width * scale)
    new_height = int(logo_height * scale)

    image = pygame.transform.smoothscale(logo,
                                         (new_width, new_height))

    # Create timer for intro length
    duration = 5000
    start_time = pygame.time.get_ticks()
    clock = pygame.time.Clock()

    # Play intro music
    ding = pygame.mixer.Sound('assets/cheer.wav')
    ding.set_volume(0.5)
    ding.play()

    elapsed = 0
    fade_duration = 1500
    zoom_amount = 0.1
    while elapsed < duration:
        elapsed = pygame.time.get_ticks() - start_time

        # Create fade in effect
        if elapsed < fade_duration:
            alpha = int((elapsed / fade_duration) * 255)

        # Create fade out effect
        elif elapsed >= (duration - fade_duration):
            alpha = int(((duration - elapsed) / fade_duration) * 255)

        else:
            alpha = 255


        # Create zoom in effect
        zoom_progress = min(elapsed / duration, 1.0)
        zoom_scale = 1.0 + (zoom_progress * zoom_amount)

        zoom_width = int(new_width * zoom_scale)
        zoom_height = int(new_height * zoom_scale)
        image = pygame.transform.smoothscale(logo,
                                     (zoom_width, zoom_height))

        image_rect = image.get_rect(center=(screen_width // 2, screen_height // 2))
        image.set_alpha(alpha)

        # Create rectangle for logo
        screen.fill((0, 0, 0))
        screen.blit(image, image_rect)
        pygame.display.flip()

        # Set fps to 60
        clock.tick(60)

        # Create event handling
        for event in pygame.event.get():

            if event.type == pygame.KEYDOWN:
                ding.stop()
                return

            elif event.type == pygame.MOUSEBUTTONDOWN:
                ding.stop()
                return

            elif event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
