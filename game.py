# Import required libraries
import pygame
import random
import intro
import json
from pathlib import Path

pygame.init()

# Create game window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Number Guessing Game')

# Create trophy image
trophy = pygame.image.load('assets/trophy.png').convert_alpha()
trophy = pygame.transform.smoothscale(trophy, (40, 40))

# Call intro
intro.play_intro(screen)

# Add music to game
pygame.mixer.init()
pygame.mixer.music.load('assets/music.mp3')
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)
music_muted = False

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
font2 = pygame.font.SysFont('Arial', 22, True)
font3 = pygame.font.SysFont('Arial', 32)
font4 = pygame.font.SysFont('Arial', 18)

title = font.render('Guess The Number', True, (255, 255, 255))
title_rect = title.get_rect(center=(screen.get_width() // 2, 80))

# Create dynamic max number
max_number = 100

# Create difficulty boxes
easy = pygame.Rect(250, 200, 300, 70)
medium = pygame.Rect(250, 290, 300, 70)
hard = pygame.Rect(250, 380, 300, 70)
extreme = pygame.Rect(250, 470, 300, 70)

# Create hidden menu
extreme_unlocked = False
show_unlock_popup = False
secret_menu_unlocked = False

secret_menu = pygame.Rect(580, 470, 180, 70)

# Create hidden menu buttons
impossible_mode = pygame.Rect(250, 190, 300, 70)
statistics = pygame.Rect(250, 280, 300, 70)
credits = pygame.Rect(250, 370, 300, 70)

# Create achievement popup
popup = pygame.Rect(0, 0, 500, 300)
popup.center = (screen.get_width() // 2, screen.get_height() // 2)
continue_button = pygame.Rect(0, 0, 160, 40)
continue_button.center = (popup.centerx, popup.bottom - 35)

# Create dimmed background
dim_surface = pygame.Surface((screen.get_size()))
dim_surface.fill((0, 0, 0))
dim_surface.set_alpha(160)

# Create achievement text
achievement_text = font2.render('Achievement Unlocked!', True, (251, 192, 36))
achievement_rect = achievement_text.get_rect(center=(popup.centerx, 225))
extreme_text = font.render('Extreme Mode', True, (168, 85, 247))
extreme_rect = extreme_text.get_rect(center=(popup.centerx, 275))
message1_text = font4.render('You have achieved a 5-win streak!', True, (255, 255, 255))
message1_rect = message1_text.get_rect(center=(popup.centerx,  330))
message2_text = font4.render('New difficulty unlocked: 1-1000', True, (255, 255, 255))
message2_rect = message2_text.get_rect(center=(popup.centerx,  375))

# Create difficulty based win streaks
streaks = {
    'easy': {'win_streak': 0, 'best_streak': 0},
    'medium': {'win_streak': 0, 'best_streak': 0},
    'hard': {'win_streak': 0, 'best_streak': 0}
}
difficulty = None

# Intialize statistics variables
stats = {
    'games_played': 0,
    'games_won': 0,
    'games_lost': 0,
    'total_guesses': 0
}

# Create save file location
SAVE_FOLDER = Path.home() / 'GuessTheNumber'
SAVE_FOLDER.mkdir(exist_ok=True)
SAVE_FILE = SAVE_FOLDER / 'save_data.json'

# Create guess box
box = pygame.Rect(300, 250, 200, 60)

# Create string for user input
user_input = ''

# Initialize game variables
secret_number = 0
max_attempts = 5
attempts = 0
feedback = ''
game_over = False
won = False
feedback_color = (0, 0, 0)

# Create save data function
def save_data():
    data = {
        'stats': stats,
        'streaks': streaks,
        'extreme_unlocked': extreme_unlocked,
        'secret_menu_unlocked': secret_menu_unlocked,
        'music_muted': music_muted
    }

    with open(SAVE_FILE, 'w') as file:
        json.dump(data, file, indent=4)

# Create reset stats function
def reset_stats():
    for key in stats:
        stats[key] = 0

    save_data()

# Create load function
def load_data():
    global extreme_unlocked, secret_menu_unlocked, music_muted

    if SAVE_FILE.exists():
        try:
            with open(SAVE_FILE, 'r') as file:
                data = json.load(file)

            stats.update(data.get('stats', {}))
            streaks.update(data.get('streaks', {}))

            extreme_unlocked = data.get('extreme_unlocked', False)
            secret_menu_unlocked = data.get('secret_menu_unlocked', False)
            music_muted = data.get('music_muted', False)

        except (OSError, ValueError):
            print('Unable to load save data.')

# Create function to submit guess
def submit_guess():
    global user_input, feedback, attempts, feedback_color, game_over, won, difficulty, streaks, extreme_unlocked, show_unlock_popup, secret_menu_unlocked
    if len(user_input) != 0 and not game_over:
        guess = int(user_input)

        if guess < 1 or guess > max_number:
            feedback = f'Oops out of bounds! Please enter a number between 1 and {max_number:,}.'
            feedback_color = (248, 113, 113)
            buzzer.play()

        else:

            # Add to attempt counter
            attempts += 1
            stats['total_guesses'] += 1

            if guess == secret_number and attempts == 1:
                feedback = f'Winner! You found the number {secret_number:,} on your first try, Bravo!'
                feedback_color = (74, 222, 128)
                game_over = True
                won = True
                if difficulty in streaks:
                    streaks[difficulty]['win_streak'] += 1
                cheer.play()

            elif guess == secret_number:
                feedback = f'Winner! The number was {secret_number:,}. It took you {attempts} attempts, Good work!'
                feedback_color = (74, 222, 128)
                game_over = True
                won = True
                if difficulty in streaks:
                    streaks[difficulty]['win_streak'] += 1
                cheer.play()

            elif attempts == max_attempts:
                feedback = f'Game Over! The number was {secret_number:,}. Better luck next time :)'
                feedback_color = (248, 113, 113)
                game_over = True
                if difficulty in streaks:
                    streaks[difficulty]['win_streak'] = 0
                buzzer.play()

            elif guess > secret_number:
                feedback = f'Too high! Try a lower number.'
                feedback_color = (251, 192, 36)
                buzzer.play()

            elif guess < secret_number:
                feedback = f'Too low! Try a higher number.'
                feedback_color = (251, 192, 36)
                buzzer.play()

        # Track wins and losses
        if game_over:
            stats['games_played'] += 1
            if won:
                stats['games_won'] += 1
            else:
                stats['games_lost'] += 1

        if difficulty in streaks:
            if streaks[difficulty]['win_streak'] > streaks[difficulty]['best_streak']:
                streaks[difficulty]['best_streak'] = streaks[difficulty]['win_streak']
                if streaks[difficulty]['best_streak'] >= 5 and extreme_unlocked == False:
                    extreme_unlocked = True
                    show_unlock_popup = True

    # Check if hidden menu is unlocked
    if won and difficulty == 'extreme':
        secret_menu_unlocked = True

    # Reset user input for retry
    user_input = ''

    # Save data
    save_data()

# Create rectangle for restart button
restart_button = pygame.Rect(300, 450, 200, 50)

# Create rectangle for submit button
submit_button = pygame.Rect(300, 330, 200, 50)

# Create rectangle for main menu button
main_menu = pygame.Rect(300, 520, 200, 50)

# Create mute music button
music_button = pygame.Rect(20, 540, 140, 40)

# Create reset stats button
reset_stats_button = pygame.Rect(300, 440, 200, 50)

# Create function to restart game
def restart_game():
    global secret_number, attempts, feedback, game_over, won, feedback_color, user_input
    secret_number = random.randint(1, max_number)
    attempts = 0
    feedback = ''
    game_over = False
    won = False
    feedback_color = (0, 0, 0)
    user_input = ''
    cheer.stop()

# Create return to menu function
def return_to_menu():
    global game_state

    if difficulty in streaks and not game_over and attempts > 0:
        streaks[difficulty]['win_streak'] = 0

    if difficulty == 'impossible':
        pygame.mixer.music.load('assets/music.mp3')
        pygame.mixer.music.set_volume(0 if music_muted else 0.3)
        pygame.mixer.music.play(-1)

    game_state = 'menu'

# Create heart spacing
heart_spacing = 40

# Create menu game state
game_state = 'menu'

# Load saved progress
load_data()
pygame.mixer.music.set_volume(0 if music_muted else 0.3)

while running:
    screen.fill(BACKGROUND_COLOR)

    # Get mouse position on screen
    mouse_position = pygame.mouse.get_pos()

    if game_state == 'menu':
        menu_subtitle = font2.render('Select Difficulty', True, (255, 255, 255))
        comment2_rect = menu_subtitle.get_rect(center=(screen.get_width() // 2, 140))
        screen.blit(title, title_rect)
        screen.blit(menu_subtitle, comment2_rect)

        # Create easy box
        easy_color = (74, 222, 128)
        if easy.collidepoint(mouse_position):
            easy_color = (134, 239, 172)
        pygame.draw.rect(screen, easy_color, easy, border_radius=10)
        easy_text = font2.render('Easy', True, (22, 40, 56))
        easy_input = easy_text.get_rect(center=(easy.centerx, easy.centery - 12))
        easy_subtitle_text = font4.render('1-10', True, (22, 40, 56))
        easy_subtitle_input = easy_subtitle_text.get_rect(center=(easy.centerx, easy.centery + 12))
        screen.blit(easy_text, easy_input)
        screen.blit(easy_subtitle_text, easy_subtitle_input)

        # Create medium box
        medium_color = (251, 192, 36)
        if medium.collidepoint(mouse_position):
            medium_color = (253, 230, 138)
        pygame.draw.rect(screen, medium_color, medium, border_radius=10)
        medium_text = font2.render('Medium', True, (22, 40, 56))
        medium_input = medium_text.get_rect(center=(medium.centerx, medium.centery - 12))
        medium_subtitle_text = font4.render('1-50', True, (22, 40, 56))
        medium_subtitle_input = medium_subtitle_text.get_rect(center=(medium.centerx, medium.centery + 12))
        screen.blit(medium_text, medium_input)
        screen.blit(medium_subtitle_text, medium_subtitle_input)

        # Create hard box
        hard_color = (248, 113, 113)
        if hard.collidepoint(mouse_position):
            hard_color = (252, 165, 165)
        pygame.draw.rect(screen, hard_color, hard, border_radius=10)
        hard_text = font2.render('Hard', True, (22, 40, 56))
        hard_input = hard_text.get_rect(center=(hard.centerx, hard.centery - 12))
        hard_subtitle_text = font4.render('1-100', True, (22, 40, 56))
        hard_subtitle_input = hard_subtitle_text.get_rect(center=(hard.centerx, hard.centery + 12))
        screen.blit(hard_text, hard_input)
        screen.blit(hard_subtitle_text, hard_subtitle_input)

        # Create extreme box
        if extreme_unlocked:
            extreme_color = (168, 85, 247)
            if extreme.collidepoint(mouse_position):
                extreme_color = (192, 132, 252)
            pygame.draw.rect(screen, extreme_color, extreme, border_radius=10)
            extreme_text = font2.render('Extreme', True, (22, 40, 56))
            extreme_input = extreme_text.get_rect(center=(extreme.centerx, extreme.centery - 12))
            extreme_subtitle_text = font4.render('1-1000', True, (22, 40, 56))
            extreme_subtitle_input = extreme_subtitle_text.get_rect(center=(extreme.centerx, extreme.centery + 12))
            screen.blit(extreme_text, extreme_input)
            screen.blit(extreme_subtitle_text, extreme_subtitle_input)

        # Create secret menu logic
        if secret_menu_unlocked:

            secret_menu_color = (212, 175, 55)

            if secret_menu.collidepoint(mouse_position):
                secret_menu_color = (245, 215, 110)

            pygame.draw.rect(screen, secret_menu_color, secret_menu, border_radius=10)

            secret_menu_text = font2.render('Secret Menu', True, (22, 40, 56))
            secret_menu_rect = secret_menu_text.get_rect(center=secret_menu.center)
            screen.blit(secret_menu_text, secret_menu_rect)

    elif game_state == 'playing':

        screen.blit(title, title_rect)
        comment1 = font2.render(f'I am thinking of a number between 1-{max_number:,}', True, (255, 255, 255))
        comment1_rect = comment1.get_rect(center=(screen.get_width() // 2, 140))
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

        # Show user input on screen
        input_text = font.render(user_input, True, (255, 255, 255))
        input_rect = input_text.get_rect(center=box.center)
        screen.blit(input_text, input_rect)

        # Show feedback on screen
        feedback_text = font2.render(feedback, True, feedback_color)
        feedback_input = feedback_text.get_rect(center=(screen.get_width() // 2, 415))
        screen.blit(feedback_text, feedback_input)

        # Create visual hearts for remaining attempts
        total_spacing = (max_attempts - 1) * heart_spacing
        center = screen.get_width() // 2
        heart_x = center - (total_spacing // 2)

        remaining_attempts = max_attempts - attempts
        if won:
            remaining_attempts += 1

        for attempt in range(max_attempts):
            x = heart_x + attempt * heart_spacing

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

        # Create main menu button
        if game_state == 'playing':
            main_menu_color = (100, 116, 139)
            if main_menu.collidepoint(mouse_position):
                main_menu_color = (148, 163, 184)
            pygame.draw.rect(screen, main_menu_color, main_menu, border_radius=10)
            menu_text = font2.render('Main Menu', True, (22, 40, 56))
            menu_rect = menu_text.get_rect(center=main_menu.center)
            screen.blit(menu_text, menu_rect)

        # Create win streak displays
        if difficulty in streaks:
            win_streak_text = font2.render(f'Win Streak: {streaks[difficulty]['win_streak']}',  True, (74, 222, 128))
            win_streak_rect = win_streak_text.get_rect(topleft=(20, 20))
            best_streak_text = font2.render(f'Best Streak: {streaks[difficulty]['best_streak']}', True, (251, 192, 36))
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

    # Create hidden menu state
    elif game_state == 'hidden':
        secret_title = font.render('Secret Menu', True, (212, 175, 55))
        secret_title_rect = secret_title.get_rect(center=(400, 80))
        screen.blit(secret_title, secret_title_rect)

        # Create hidden menu buttons
        hidden_buttons = [
            (impossible_mode, 'Impossible Mode'),
            (statistics, 'Statistics'),
            (credits, 'Developer Credits')
        ]

        for button, name in hidden_buttons:
            color = (212, 175, 55)

            if button.collidepoint(mouse_position):
                color = (245, 215, 110)

            pygame.draw.rect(screen, color, button, border_radius=10)

            button_text = font2.render(name, True, (22, 40, 56))
            button_rect = button_text.get_rect(center=button.center)
            screen.blit(button_text, button_rect)

        # Create main menu button
        main_menu_color = (100, 116, 139)

        if main_menu.collidepoint(mouse_position):
            main_menu_color = (148, 163, 184)

        pygame.draw.rect(screen, main_menu_color, main_menu, border_radius=10)

        menu_text = font2.render('Main Menu', True, (22, 40, 56))
        menu_rect = menu_text.get_rect(center=main_menu.center)
        screen.blit(menu_text, menu_rect)

    # Create statistics state
    elif game_state == 'statistics':
        stats_title = font.render('Statistics', True, (212, 175, 55))
        stats_title_rect = stats_title.get_rect(center=(400, 80))
        screen.blit(stats_title, stats_title_rect)

        # Calculate win rate
        if stats['games_played'] > 0:
            win_rate = stats['games_won'] / stats['games_played'] * 100
        else:
            win_rate = 0

        # Create statistics list
        stats_list = [
            ('Games Played', stats['games_played']),
            ('Games Won', stats['games_won']),
            ('Games Lost', stats['games_lost']),
            ('Win Rate', f'{win_rate:.1f}%'),
            ('Total Guesses', stats['total_guesses'])
        ]

        # Draw statistics
        for i, (name, value) in enumerate(stats_list):
            stats_box = pygame.Rect(150, 120 + i * 60, 500, 50)

            pygame.draw.rect(screen, (32, 57, 77), stats_box, border_radius=8)

            name_text = font2.render(name, True, (255, 255, 255))
            value_text = font2.render(str(value), True, (212, 175, 55))

            screen.blit(name_text, name_text.get_rect(midleft=(175, stats_box.centery)))
            screen.blit(value_text, value_text.get_rect(midright=(625, stats_box.centery)))

            # Create reset statistics button
            reset_color = (248, 113, 113)

            if reset_stats_button.collidepoint(mouse_position):
                reset_color = (252, 165, 165)

            pygame.draw.rect(screen, reset_color, reset_stats_button,
                             border_radius=10)

            reset_text = font2.render('Reset Statistics', True, (22, 40, 56))
            reset_rect = reset_text.get_rect(center=reset_stats_button.center)
            screen.blit(reset_text, reset_rect)

        back_color = (100, 116, 139)

        if main_menu.collidepoint(mouse_position):
            back_color = (148, 163, 184)

        pygame.draw.rect(screen, back_color, main_menu, border_radius=10)

        back_text = font2.render('Back', True, (22, 40, 56))
        screen.blit(back_text, back_text.get_rect(center=main_menu.center))

    # Create developer credits section
    elif game_state == 'credits':
        credits_title = font.render('Developer Credits', True, (212, 175, 55))
        screen.blit(credits_title, credits_title.get_rect(center=(400, 80)))

        # Create credits text
        credits_list = [
            ('Designed & Developed by', font4, (165, 180, 196), 200),
            ('Broney Gadman', font, (212, 175, 55), 240),
            ('Built with Python & Pygame', font2, (255, 255, 255), 320),
            ('December 2026', font4, (165, 180, 196), 360),
            ('Thank you for playing!', font2, (255, 255, 255), 440)
        ]

        for name, text_font, color, y in credits_list:
            credits_text = text_font.render(name, True, color)
            screen.blit(credits_text, credits_text.get_rect(center=(400, y)))

        # Create divider
        pygame.draw.line(screen, (212, 175, 55), (250, 280), (550, 280), 1)


        # Create back button
        back_color = (100, 116, 139)

        if main_menu.collidepoint(mouse_position):
            back_color = (148, 163, 184)

        pygame.draw.rect(screen, back_color, main_menu, border_radius=10)

        back_text = font2.render('Back', True, (22, 40, 56))
        screen.blit(back_text, back_text.get_rect(center=main_menu.center))


    # Create mute music box
    music_color = (100, 116, 139)
    if music_button.collidepoint(mouse_position):
        music_color = (148, 163, 184)
    pygame.draw.rect(screen, music_color, music_button, border_radius=15)

    if music_muted:
        music_text = font4.render('Unmute Music', True, (255, 255, 255))
    else:
        music_text = font4.render('Mute Music', True, (255, 255, 255))

    music_rect = music_text.get_rect(center=music_button.center)
    screen.blit(music_text, music_rect)

    # Create achievement popup
    if show_unlock_popup:
        screen.blit(dim_surface, (0, 0))
        pygame.draw.rect(screen, (22, 40, 56), popup, border_radius=15)
        pygame.draw.rect(screen, (168, 85, 247), popup, width=3, border_radius=15)
        trophy_rect = trophy.get_rect(midtop=(popup.centerx, popup.top + 15))
        screen.blit(trophy, trophy_rect)
        screen.blit(achievement_text, achievement_rect)
        screen.blit(extreme_text, extreme_rect)
        screen.blit(message1_text, message1_rect)
        screen.blit(message2_text, message2_rect)

        # Create continue button
        continue_color = (168, 85, 247)
        if continue_button.collidepoint(mouse_position):
            continue_color = (192, 132, 252)
        pygame.draw.rect(screen, continue_color, continue_button, border_radius=10)
        continue_text = font2.render('Continue', True, (255, 255, 255))
        continue_rect = continue_text.get_rect(center=(continue_button.center))
        screen.blit(continue_text, continue_rect)

    # Create page refresh
    pygame.display.flip()
    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
             running = False

        # Create logic for continue button
        elif show_unlock_popup:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    show_unlock_popup = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if continue_button.collidepoint(event.pos):
                    show_unlock_popup = False

        # Create logic for mute music button
        elif event.type == pygame.MOUSEBUTTONDOWN and music_button.collidepoint(event.pos):
            if not music_muted:
                music_muted = True
                pygame.mixer.music.set_volume(0)
            else:
                music_muted = False
                pygame.mixer.music.set_volume(0.3)

        # Create menu game state
        elif game_state == 'menu':
            difficulty = None

            if event.type == pygame.MOUSEBUTTONDOWN:
                if easy.collidepoint(event.pos):
                    max_attempts = 3
                    max_number = 10
                    secret_number = random.randint(1, max_number)
                    difficulty = 'easy'
                    restart_game()
                    game_state = 'playing'

                elif medium.collidepoint(event.pos):
                    max_attempts = 5
                    max_number = 50
                    secret_number = random.randint(1, max_number)
                    difficulty = 'medium'
                    restart_game()
                    game_state = 'playing'

                elif hard.collidepoint(event.pos):
                    max_attempts = 5
                    max_number = 100
                    secret_number = random.randint(1, max_number)
                    difficulty = 'hard'
                    restart_game()
                    game_state = 'playing'

                elif extreme.collidepoint(event.pos) and extreme_unlocked:
                    max_attempts = 10
                    max_number = 1000
                    difficulty = 'extreme'
                    secret_number = random.randint(1, max_number)
                    restart_game()
                    game_state = 'playing'

                elif secret_menu.collidepoint(event.pos) and secret_menu_unlocked:
                    game_state = 'hidden'
                    pygame.mixer.music.load('assets/secret_music.mp3')
                    pygame.mixer.music.set_volume(0 if music_muted else 0.3)
                    pygame.mixer.music.play(-1)

        # Create playing game state
        elif game_state == 'playing':
            if event.type == pygame.KEYDOWN and event.key == pygame.K_m:
                return_to_menu()

            elif event.type == pygame.KEYDOWN and not game_over:

                if event.key == pygame.K_BACKSPACE:
                    user_input = user_input[:-1]

                elif event.key == pygame.K_RETURN:
                    submit_guess()

                elif event.unicode.isdigit() and len(user_input) < len(str(max_number)):
                    user_input += event.unicode

            # Connect click to button
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if submit_button.collidepoint(event.pos):
                    submit_guess()
                elif game_over and restart_button.collidepoint(event.pos):
                    restart_game()
                elif main_menu.collidepoint(event.pos):
                    return_to_menu()

            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_over:
                restart_game()

        # Create hidden menu state
        elif game_state == 'hidden':
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                game_state = 'menu'

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if main_menu.collidepoint(event.pos):
                    game_state = 'menu'

                elif impossible_mode.collidepoint(event.pos):
                    max_attempts = 10
                    max_number = 1000000
                    difficulty = 'impossible'
                    restart_game()
                    game_state = 'playing'

                elif statistics.collidepoint(event.pos):
                    game_state = 'statistics'

                elif credits.collidepoint(event.pos):
                    game_state = 'credits'

            # Restore original music when leaving
            if game_state == 'menu':
                pygame.mixer.music.load('assets/music.mp3')
                pygame.mixer.music.set_volume(0 if music_muted else 0.3)
                pygame.mixer.music.play(-1)

        # Handle statistics events
        elif game_state in ('statistics', 'credits'):
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                game_state = 'hidden'

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if main_menu.collidepoint(event.pos):
                    game_state = 'hidden'

                elif game_state == 'statistics' and reset_stats_button.collidepoint(event.pos):
                    reset_stats()

save_data()
pygame.quit()
