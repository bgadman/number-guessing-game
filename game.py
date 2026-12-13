# Import required libraries
import pygame
import random
import intro

pygame.init()

# Create game window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Number Guessing Game')

# Call intro
intro.play_intro(screen)

# Add music to game
pygame.mixer.init()
pygame.mixer.music.load('assets/music.mp3')
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

# Add sound effects
buzzer = pygame.mixer.Sound('assets/buzzer.wav')
buzzer.set_volume(0.5)
cheer = pygame.mixer.Sound('assets/cheer.wav')
cheer.set_volume(0.5)

# Create background color
BACKGROUND_COLOR = (22, 40, 56)

# Create rules for window
running = True
clock = pygame.time.Clock()

# Create fonts
font = pygame.font.SysFont('Arial', 40, bold=True)
font2 = pygame.font.SysFont('Arial', 22)
font3 = pygame.font.SysFont('Arial', 32)

title = font.render('Guess The Number', True, (255, 255, 255))
title_rect = title.get_rect(center=(screen.get_width() // 2, 80))

comment1 = font2.render('I am thinking of a number between 1-100.', True, (255, 255, 255))
comment1_rect = comment1.get_rect(center=(screen.get_width() // 2, 140))

# Create guess box
box = pygame.Rect(300, 250, 200, 60)

# Create string for user input
user_input = ''

# Initialize game variables
secret_number = random.randint(1, 100)
print(secret_number)
max_attempts = 5
attempts = 0
feedback = ''
game_over = False
won = False
feedback_color = (0, 0, 0)
win_streak = 0
best_streak = 0

# Create function to submit guess
def submit_guess():
    global user_input, feedback, attempts, feedback_color, game_over, won, win_streak, best_streak
    if len(user_input) != 0 and not game_over:
        guess = int(user_input)

        if guess < 1 or guess > 100:
            feedback = 'Oops out of bounds! Please enter a number between 1 and 100.'
            feedback_color = (248, 113, 113)
            buzzer.play()

        else:

            # Add to attempt counter
            attempts += 1

            if guess == secret_number and attempts == 1:
                feedback = f'Winner! You found the number {secret_number} on your first try, Bravo!'
                feedback_color = (74, 222, 128)
                game_over = True
                won = True
                win_streak += 1
                cheer.play()

            elif guess == secret_number:
                feedback = f'Winner! The number was {secret_number}. It took you {attempts} attempts, Good work!'
                feedback_color = (74, 222, 128)
                game_over = True
                won = True
                win_streak += 1
                cheer.play()

            elif attempts == max_attempts:
                feedback = f'Game Over! The number was {secret_number}. Better luck next time :)'
                feedback_color = (248, 113, 113)
                game_over = True
                win_streak = 0
                buzzer.play()

            elif guess > secret_number:
                feedback = f'Too high! Try a lower number.'
                feedback_color = (251, 192, 36)
                buzzer.play()

            elif guess < secret_number:
                feedback = f'Too low! Try a higher number.'
                feedback_color = (251, 192, 36)
                buzzer.play()

    if win_streak > best_streak:
        best_streak = win_streak


    # Reset user input for retry
    user_input = ''

# Create rectangle for restart button
restart_button = pygame.Rect(300, 470, 200, 50)

# Create rectangle for submit button
submit_button = pygame.Rect(300, 330, 200, 50)

# Create function to restart game
def restart_game():
    global secret_number, attempts, feedback, game_over, won, feedback_color, user_input
    secret_number = random.randint(1, 100)
    print(secret_number)
    attempts = 0
    feedback = ''
    game_over = False
    won = False
    feedback_color = (0, 0, 0)
    user_input = ''

while running:
    screen.fill(BACKGROUND_COLOR)
    screen.blit(title, title_rect)
    screen.blit(comment1, comment1_rect)

    # Create remaining guesses textbox
    if not won:

        if max_attempts - attempts > 1:
            comment2 = font2.render(f'You have {max_attempts - attempts} guesses remaining.', True, (255, 255, 255))
        elif max_attempts - attempts == 1:
            comment2 = font2.render(f'You have {max_attempts - attempts} guess remaining.', True, (255, 255, 255))
        else:
            comment2 = font2.render('You have no guesses remaining.', True, (255, 255, 255))

    comment2_rect = comment2.get_rect(center=(screen.get_width() // 2, 170))
    screen.blit(comment2, comment2_rect)

    pygame.draw.rect(screen, (102, 192, 244), box, 2, border_radius=10)

    # Get mouse position on screen
    mouse_position = pygame.mouse.get_pos()

    # Show user input on screen
    input_text = font.render(user_input, True, (255, 255, 255))
    input_rect = input_text.get_rect(center=box.center)
    screen.blit(input_text, input_rect)

    # Show feedback on screen
    feedback_text = font2.render(feedback, True, feedback_color)
    feedback_input = feedback_text.get_rect(center=(screen.get_width() // 2, 420))
    screen.blit(feedback_text, feedback_input)

    # Create visual hearts for remaining attempts
    remaining_attempts = max_attempts - attempts
    if won:
        remaining_attempts += 1

    for attempt in range(max_attempts):
        x = 320 + attempt * 40

        if attempt < remaining_attempts:
            heart_color = (255, 0, 0)
        else:
            heart_color = (128, 128, 128)

        heart_text = font3.render('♥', True, heart_color)
        heart_input = heart_text.get_rect(center=(x, 210))
        screen.blit(heart_text, heart_input)

    # Create submit button
    submit_color = (102, 192, 244)
    if game_over:
        submit_color = (128, 128, 128)
    elif submit_button.collidepoint(mouse_position):
        submit_color = (140, 210, 255)
    pygame.draw.rect(screen, submit_color, submit_button, border_radius=10)
    button_text = font2.render('Submit', True, (22, 40, 56))
    button_input = button_text.get_rect(center=submit_button.center)
    screen.blit(button_text, button_input)

    # Create restart button
    if game_over:
        restart_color = (102, 192, 244)
        if restart_button.collidepoint(mouse_position):
            restart_color = (140,210,255)
        pygame.draw.rect(screen, restart_color, restart_button, border_radius=10)
        restart_text = font2.render('Play Again', True, (22, 40, 56))
        restart_rect = restart_text.get_rect(center=restart_button.center)
        screen.blit(restart_text, restart_rect)

    # Create win streak displays
    win_streak_text = font2.render(f'Win Streak: {win_streak}',  True, (74, 222, 128))
    win_streak_rect = win_streak_text.get_rect(topleft=(20, 20))
    best_streak_text = font2.render(f'Best Streak: {best_streak}', True, (251, 192, 36))
    best_streak_rect = best_streak_text.get_rect(topright=(780, 20))
    screen.blit(win_streak_text, win_streak_rect)
    screen.blit(best_streak_text, best_streak_rect)

    # Create blinking cursor
    ticks = pygame.time.get_ticks()
    blinking_cursor = ticks % 1000

    if blinking_cursor < 500 and not game_over:
        cursor_x = input_rect.right + 5
        cursor_y = input_rect.centery - 15
        cursor_bottom = input_rect.centery + 15
        pygame.draw.line(screen,(255, 255, 255),(cursor_x, cursor_y)
                         ,(cursor_x, cursor_bottom),2)


    pygame.display.flip()
    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.KEYDOWN and not game_over:

            if event.key == pygame.K_BACKSPACE:
                user_input = user_input[:-1]

            elif event.key == pygame.K_RETURN:
                submit_guess()

            elif event.unicode.isdigit() and len(user_input) < 3:
                user_input += event.unicode

        # Connect click to button
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if submit_button.collidepoint(event.pos):
                submit_guess()
            elif game_over and restart_button.collidepoint(event.pos):
                restart_game()

        elif event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_over:
            restart_game()

        elif event.type == pygame.QUIT:
             running = False



pygame.quit()
