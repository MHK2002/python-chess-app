import pygame
import chess
from ai import get_ai_move
from ui import draw_board, draw_pieces, highlight_moves

pygame.init()

WIDTH, HEIGHT = 640, 640
SQUARE_SIZE = WIDTH // 8
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Chess")

clock = pygame.time.Clock()

board = chess.Board()
selected_square = None
legal_moves = []
mode = "PVP"  # or "AI"

running = True
while running:
    clock.tick(60)
    screen.fill((255, 255, 255))

    draw_board(screen)
    draw_pieces(screen, board)
    highlight_moves(screen, legal_moves)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            col = x // SQUARE_SIZE
            row = 7 - (y // SQUARE_SIZE)
            square = chess.square(col, row)

            if selected_square is None:
                piece = board.piece_at(square)
                if piece and piece.color == board.turn:
                    selected_square = square
                    legal_moves = [
                        move.to_square
                        for move in board.legal_moves
                        if move.from_square == square
                    ]
            else:
                move = chess.Move(selected_square, square)
                if move in board.legal_moves:
                    board.push(move)

                    if mode == "AI" and not board.is_game_over():
                        ai_move = get_ai_move(board)
                        board.push(ai_move)

                selected_square = None
                legal_moves = []

    pygame.display.flip()

pygame.quit()
