import pygame, sys 
import numpy as np

pygame.init()

WIDTH = 600
HEIGHT = 600
LINE_WIDTH = 10
BOARD_ROWS = 3
BOARD_COLS = 3
CIRCLE_RADIUS = 60
CIRCLE_WIDTH = 15
CROSS_WIDTH = 25
SPACE = 55
CROSS_COLOR = (255, 255, 255 )

# rgb:
RED = ( 255, 0, 0 )
LINE = ( 28, 250, 156 )
CIRCLE_COLOR = ( 255, 255, 255 )

screen = pygame.display.set_mode( (WIDTH, HEIGHT) )
pygame.display.set_caption( ' TIC TAC TOE ' )
screen.fill( RED )



#BOARD 

board = np.zeros ( (BOARD_ROWS, BOARD_COLS) )
# print(board)







def draw_lines():

    # 1 horizontal
    pygame.draw.line( screen, LINE, (0, 200), (600, 200), LINE_WIDTH )
    # 2
    pygame.draw.line( screen, LINE, (0, 400), (600, 400), LINE_WIDTH )


    # 1 vertical
    pygame.draw.line( screen, LINE, (200, 0), (200, 600), LINE_WIDTH )
    # 2 vertical
    pygame.draw.line( screen, LINE, (400, 0), (400, 600), LINE_WIDTH )




def draw_figures():
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 1:
                pygame.draw.circle( screen,  CIRCLE_COLOR, (int(col * 200 + 100), int( row * 200 + 100)), CIRCLE_RADIUS, CIRCLE_WIDTH ) 
            elif board[row][col] == 2:
                pygame.draw.line( screen, CIRCLE_COLOR, ( col * 200 + SPACE, row * 200 + 200 - SPACE ), ( col * 200 + 200 - SPACE, row * 200 + SPACE ), CROSS_WIDTH )

                pygame.draw.line( screen, CIRCLE_COLOR, ( col * 200 )  )




def mark_square(row, col, player):
    board[row][col] = player


def available_squares(row, col):
    if board[row][col] == 0:
        return True
    else:
        return False


def is_board_full ():
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 0:
                return False   #  Board ki full? na
            else:
                return True    #  Board ki full? yes
       
    return True # Board jdi empty square na pai tahole true









draw_lines()

player = 1


# MAIN-LOOP

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:

            mouseX = event.pos[0] # x
            mouseY = event.pos[1] # y

            print(mouseX)
            print(mouseY)


            clicked_row = int(mouseY // 200)
            clicked_col = int(mouseX // 200)


            if available_squares(clicked_row, clicked_col):
                if player == 1:
                    mark_square(clicked_row, clicked_col, 1)
                    player = 2

                elif player == 2:
                    mark_square(clicked_row, clicked_col, 2)
                    player = 1

                draw_figures()

                print(board)
              



            








    pygame.display.update()        























            