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
