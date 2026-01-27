import pygame
import chess
from ai import get_ai_move
from ui import draw_board, draw_pieces, highlight_moves, draw_menu, draw_text

pygame.init()

WIDTH, HEIGHT = 640, 700
SQUARE_SIZE = WIDTH // 8

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Chess")

clock = pygame.time.Clock()

board = chess.Board()
selected_square = None
legal_moves = []

mode = None          # "PVP" or "AI"
state = "MENU"      # "MENU" or "GAME"

font = pygame.font.SysFont(None, 36)

# ---- AI Delay State ----
ai_thinking = False
ai_move_time = 0
AI_DELAY = 700  # milliseconds

running = True
while running:
    clock.tick(60)
    screen.fill((245, 245, 245))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # -------- MENU STATE --------
        if state == "MENU":
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()

                # Pass and Play button
                if 210 <= x <= 430 and 320 <= y <= 368:
                    mode = "PVP"
                    board.reset()
                    selected_square = None
                    legal_moves = []
                    state = "GAME"

                # Vs AI button
                if 210 <= x <= 430 and 380 <= y <= 428:
                    mode = "AI"
                    board.reset()
                    selected_square = None
                    legal_moves = []
                    state = "GAME"

        # -------- GAME STATE --------
        elif state == "GAME":
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()

                if y <= WIDTH and not ai_thinking:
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

                            # Trigger delayed AI move
                            if mode == "AI" and not board.is_game_over():
                                ai_thinking = True
                                ai_move_time = pygame.time.get_ticks() + AI_DELAY

                        selected_square = None
                        legal_moves = []

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    state = "MENU"
                    ai_thinking = False

    # -------- AI MOVE EXECUTION (NON-BLOCKING) --------
    if state == "GAME" and mode == "AI" and ai_thinking:
        if pygame.time.get_ticks() >= ai_move_time:
            ai_move = get_ai_move(board)
            board.push(ai_move)
            ai_thinking = False

    # -------- RENDER --------
    if state == "MENU":
        draw_menu(screen, font)

    elif state == "GAME":
        draw_board(screen)
        draw_pieces(screen, board)
        highlight_moves(screen, legal_moves)

        draw_text(
            screen,
            f"Mode: {'Pass and Play' if mode == 'PVP' else 'Vs AI'}  (ESC to Menu)",
            font,
            (20, 660),
        )

        if mode == "AI" and ai_thinking:
            draw_text(
                screen,
                "AI is thinking...",
                font,
                (460, 660),
                (120, 120, 120),
            )

    pygame.display.flip()

pygame.quit()