import pygame

from gui.board_view import BoardView
from gui.config import BACKGROUND_COLOR, BOARD_SIZE

MAX_HEIGHT = BOARD_SIZE
MAX_WIDTH = BOARD_SIZE

def run():
    pygame.init()

    screen = pygame.display.set_mode(
        (MAX_WIDTH, MAX_HEIGHT),
        pygame.SCALED
    )

    pygame.display.set_caption("Chess")
    pygame.mouse.set_visible(True)

    background = pygame.Surface(screen.get_size()).convert()
    background.fill(BACKGROUND_COLOR)

    screen.blit(background, (0, 0))
    pygame.display.flip()

    # Create board once
    board_view = BoardView()
    board = board_view.draw_board()

    clock = pygame.Clock()
    running = True

    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type   == pygame.QUIT or (
                 event.type == pygame.KEYDOWN and 
                 event.key  == pygame.K_ESCAPE
                 ):
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    board_view.handle_left_click(event.pos)
                    # board_view.move_piece(event.pos) 
                elif event.button == 3:
                    board_view.handle_right_click(event.pos)
            
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                board_view.handle_mouse_up()

            if event.type == pygame.MOUSEMOTION and event.buttons[0]:
                board_view.handle_dragging(event.pos) 

        screen.blit(background, (0, 0))
        screen.blit(board, (0, 0))
        screen.blit(board_view.draw_piece(), (0, 0))

        pygame.display.flip()

    pygame.quit()
