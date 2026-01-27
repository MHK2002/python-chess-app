import pygame
import chess

WIDTH = 640
SQUARE_SIZE = WIDTH // 8

LIGHT = (240, 217, 181)
DARK = (181, 136, 99)
HIGHLIGHT = (186, 202, 68)

PIECES = {}
for color in ["w", "b"]:
    for piece in ["p", "r", "n", "b", "q", "k"]:
        img = pygame.image.load(f"assets/pieces/{color}{piece}.png")
        PIECES[color + piece] = pygame.transform.scale(
            img, (SQUARE_SIZE, SQUARE_SIZE)
        )

def draw_board(screen):
    for row in range(8):
        for col in range(8):
            color = LIGHT if (row + col) % 2 == 0 else DARK
            pygame.draw.rect(
                screen,
                color,
                (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE),
            )

def draw_pieces(screen, board):
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece:
            col = chess.square_file(square)
            row = 7 - chess.square_rank(square)
            key = ("w" if piece.color else "b") + piece.symbol().lower()
            screen.blit(PIECES[key], (col * SQUARE_SIZE, row * SQUARE_SIZE))

def highlight_moves(screen, moves):
    for square in moves:
        col = chess.square_file(square)
        row = 7 - chess.square_rank(square)
        pygame.draw.circle(
            screen,
            HIGHLIGHT,
            (
                col * SQUARE_SIZE + SQUARE_SIZE // 2,
                row * SQUARE_SIZE + SQUARE_SIZE // 2,
            ),
            10,
        )

def draw_text(screen, text, font, pos, color=(40, 40, 40)):
    img = font.render(text, True, color)
    screen.blit(img, pos)

def draw_menu(screen, font):
    # Soft neutral background
    screen.fill((246, 246, 244))

    # Center panel
    panel = pygame.Rect(170, 170, 300, 300)
    pygame.draw.rect(screen, (255, 255, 255), panel, border_radius=10)
    pygame.draw.rect(screen, (210, 210, 210), panel, 1, border_radius=10)

    # Title
    title_font = pygame.font.SysFont("arial", 40, bold=True)
    subtitle_font = pygame.font.SysFont("arial", 20)

    title_surf = title_font.render("Chess App", True, (40, 40, 40))
    subtitle_surf = subtitle_font.render(
        "Choose a game mode", True, (120, 120, 120)
    )

    screen.blit(title_surf, (panel.centerx - title_surf.get_width() // 2, 210))
    screen.blit(subtitle_surf, (panel.centerx - subtitle_surf.get_width() // 2, 260))

    # Buttons
    button_color = (235, 235, 235)
    button_border = (180, 180, 180)
    text_color = (50, 50, 50)

    pass_btn = pygame.Rect(210, 320, 220, 48)
    ai_btn = pygame.Rect(210, 380, 220, 48)

    for rect, label in [(pass_btn, "Pass and Play"), (ai_btn, "Play vs AI")]:
        pygame.draw.rect(screen, button_color, rect, border_radius=8)
        pygame.draw.rect(screen, button_border, rect, 1, border_radius=8)

        text_surf = font.render(label, True, text_color)
        screen.blit(
            text_surf,
            (
                rect.centerx - text_surf.get_width() // 2,
                rect.centery - text_surf.get_height() // 2,
            ),
        )
