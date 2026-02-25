from copy import deepcopy
import pygame
import sys
import time
import heapq
import math
from end import *


BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREY = (150, 150, 150)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
SOFT_PINK_BETTER = (255, 160, 180)
SOFT_GREEN = (153, 204, 153)
SOFT_BLUE = (173, 216, 230)


colors_pieces = [SOFT_BLUE, SOFT_PINK_BETTER, SOFT_GREEN]  # List containing the possible colors of the pieces


class Piece:  # Initialize the row, col, color attributes of the piece
    def __init__(self, row, col, color):
        self.row = row
        self.col = col
        self.color = color

class Board:
    def __init__(self, board, target_locations, move_to_get="", move_history = []):
        self.board = deepcopy(board)    # The current state of the board (list of lists)
        self.target_locations = target_locations  # List of tuples representing the target locations for pieces
        self.pieces = self.find_pieces()   # List of Piece objects representing the pieces on the board
        self.grey_positions = self.find_grey_positions()   # List of tuples representing positions of grey squares
        self.move_to_get = move_to_get    # String representing the sequence of moves made to reach this board state
        self.move_history = [] + move_history + [self]  # List containing past states


    def children(self):
        # Returns the possible moves
        functions = [self.up, self.down, self.left, self.right]

        children = []
        for func in functions:
            child = func()
            if child:
                children.append(child)
        return children
    
    def up(self):
        state = Board(self.board, self.target_locations, self.move_to_get, self.move_history)
        movement = False
    
        for piece in state.pieces:  # Checks if it is possible to execute the move
            if piece.row != 0 and state.board[piece.row - 1][piece.col] == 0:
                movement = True
                break    # If one is able to move, the movement is possible
                
        if not movement:
            return None

        for piece in state.pieces:  # Executes the move one piece at the time
            
            while piece.row > 0 and state.board[piece.row - 1][piece.col] == 0:
                state.board[piece.row][piece.col], state.board[piece.row-1][piece.col]= 0, state.board[piece.row][piece.col]
                piece.row -= 1
        state.move_to_get+="up " 
        return state

    def down(self):
        state = Board(self.board, self.target_locations, self.move_to_get, self.move_history)
        movement = False
    
        for piece in state.pieces:  # Checks if it is possible to execute the move
            if piece.row != len(self.board) - 1 and state.board[piece.row + 1][piece.col] == 0:
                movement = True
                break     # If one is able to move, the movement is possible
                
        if not movement:
            return None

        for piece in reversed(state.pieces):  # Adjust pieces list to facilitate the movement # Executes the move one piece at the time
            
            while piece.row <  len(state.board)-1 and state.board[piece.row + 1][piece.col] == 0:
                state.board[piece.row][piece.col], state.board[piece.row + 1][piece.col]= 0, state.board[piece.row][piece.col]
                piece.row += 1 
        state.move_to_get+="down " 
        return state

    def left(self):
        state = Board(self.board, self.target_locations, self.move_to_get, self.move_history)
        movement = False
    
        for piece in state.pieces:  # Checks if it is possible to execute the move
            if piece.col != 0 and state.board[piece.row][piece.col - 1] == 0:
                movement = True
                break      # If one is able to move, the movement is possible
                
        if not movement:
            return None
        
        for piece in state.pieces:  # Executes the move one piece at the time
            
            while piece.col > 0 and state.board[piece.row][piece.col-1] == 0:
                state.board[piece.row][piece.col], state.board[piece.row][piece.col-1]= 0, state.board[piece.row][piece.col]
                piece.col -= 1 
        state.move_to_get+="left " 
        return state


    def right(self):
        state = Board(self.board, self.target_locations, self.move_to_get, self.move_history)
        movement = False
    
        for piece in state.pieces:  # Checks if it is possible to execute the move
            if piece.col != len(self.board[0]) - 1 and state.board[piece.row][piece.col + 1] == 0:
                movement = True
                break     # If one is able to move, the movement is possible
                
        if not movement:
            return None

        for piece in reversed(state.pieces):  # Adjust pieces list to facilitate the movement  # Executes the move one piece at the time
            
            while piece.col <  len(state.board[0]) - 1 and state.board[piece.row][piece.col + 1] == 0:
                state.board[piece.row][piece.col], state.board[piece.row][piece.col+1]= 0, state.board[piece.row][piece.col]
                piece.col += 1 
        state.move_to_get+="right " 
        return state


    def is_objective(self):  # Checks if the game is complete
        for piece in self.pieces:
            if (piece.row,piece.col,piece.color) not in self.target_locations:
                return False
        return True
    
    def find_pieces(self):  # Find pieces on the board and returns a list of Piece objects representing the pieces on the board.
        pieces = []
        for row in range(len(self.board)):
            for col in range(len(self.board[0])):
                if self.board[row][col] > 0:
                    pieces.append(Piece(row, col, self.board[row][col]))
        return pieces
    
    def find_grey_positions(self): # Find positions of grey squares on the board and returns a list of tuples with them
        grey_positions = []
        for row in range(len(self.board)):
            for col in range(len(self.board[0])):
                if self.board[row][col] == -1:
                    grey_positions.append((row, col))
        return grey_positions
       

    
    def __hash__(self):
        # to be able to use the state in a set
        return hash(str(self.board))

    def __eq__(self, other):
        # compares the two matrices
        return self.board == other.board
    
    def __str__(self):
        # return a string representation of the board
        return convert_board_to_str(self.board)
    


def convert_board_to_str(board):
    r = ""
    for row in range(len(board)):
        for col in range(len(board[0])):
            r += board[row][col] + " "    
        print("\n")
    return r




def run_game(board):
    initial_board = board

    # Set up the screen dimensions
    SIDE = len(board.board)
    TILE_SIZE = 100
    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 600

    # Set background colors
    BOARD_COLOR = (255, 255, 255)  # White for the board background
    SCREEN_BACKGROUND_COLOR = (0, 0, 0)  # Black for the rest of the screen background
    background_image = pygame.image.load("image56.jpg")
    background_image = pygame.transform.scale(background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        
    # Calculate the position to center the game
    board_width = SIDE * TILE_SIZE
    board_height = SIDE * TILE_SIZE
    x_offset = (SCREEN_WIDTH - board_width) // 2
    y_offset = (SCREEN_HEIGHT - board_height) // 2


    def draw_board(board):
        # Clear the screen with the screen background color
        screen.blit(background_image, (0, 0))
        # Draw the board background
        pygame.draw.rect(screen, BOARD_COLOR, (x_offset, y_offset, board_width, board_height))
        
        for row in range(SIDE):
            for col in range(SIDE):
                pygame.draw.rect(screen, BOARD_COLOR, (x_offset + col * TILE_SIZE, y_offset + row * TILE_SIZE, TILE_SIZE, TILE_SIZE))

        # Draw grey areas
        for row, col in board.grey_positions:
            pygame.draw.rect(screen, GREY, (x_offset + col * TILE_SIZE, y_offset + row * TILE_SIZE, TILE_SIZE, TILE_SIZE))

        # Draw vertical grid lines
        for col in range(SIDE + 1):
            pygame.draw.line(screen, SCREEN_BACKGROUND_COLOR, (x_offset + col * TILE_SIZE, y_offset), (x_offset + col * TILE_SIZE, y_offset + board_height))
    
        # Draw horizontal grid lines
        for row in range(SIDE + 1):
            pygame.draw.line(screen, SCREEN_BACKGROUND_COLOR, (x_offset, y_offset + row * TILE_SIZE), (x_offset + board_width, y_offset + row * TILE_SIZE))

        # Draw target locations
        for row, col, color in board.target_locations:
            pygame.draw.line(screen, colors_pieces[color-1], (x_offset + col * TILE_SIZE, y_offset + row * TILE_SIZE), (x_offset + (col + 1) * TILE_SIZE, y_offset + (row + 1) * TILE_SIZE), 3)
            pygame.draw.line(screen, colors_pieces[color-1], (x_offset + (col + 1) * TILE_SIZE, y_offset + row * TILE_SIZE), (x_offset + col * TILE_SIZE, y_offset + (row + 1) * TILE_SIZE), 3)

        for piece in board.pieces:
            pygame.draw.circle(screen, colors_pieces[piece.color-1], (x_offset + piece.col * TILE_SIZE + TILE_SIZE // 2, y_offset + piece.row * TILE_SIZE + TILE_SIZE // 2), TILE_SIZE // 3)


    running = True
    count = 0

    start = time.time()

    while running:
        draw_board(board)

        # Draw button on the top right corner for the AI hints
        button_size = 80
        button_margin = 10
        help_button_rect = pygame.Rect(SCREEN_WIDTH - 150 - button_margin, button_margin, 150, 150)
        pygame.draw.circle(screen, (255, 0, 0), (SCREEN_WIDTH - button_size // 2 - button_margin, button_size // 2 + button_margin), button_size // 2)
    
        font = pygame.font.Font(None, 80)
        text_surface = font.render("?", True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=(SCREEN_WIDTH - button_size // 2 - button_margin, button_size // 2 + button_margin))
        screen.blit(text_surface, text_rect)
        

        # Draw restart button
        button_size = 80
        button_margin = 20
        restart_button_rect = pygame.Rect(button_margin, button_margin, button_size, button_size)
        pygame.draw.circle(screen, (255, 0, 0), (button_margin + button_size // 2, button_margin + button_size // 2), button_size // 2)  # Outer red circle
        pygame.draw.circle(screen, (255, 255, 255), (button_margin + button_size // 2, button_margin + button_size // 2), button_size // 2 - 5)  # Inner white circle
        pygame.draw.circle(screen, (255, 0, 0), (button_margin + button_size // 2, button_margin + button_size // 2), button_size // 4)  # Inner red circle
        pygame.draw.arc(screen, (255, 255, 255), (button_margin + 5, button_margin + 5, button_size - 10, button_size - 10), 0, 2 * math.pi, 3)  # Inner white arc

        # Draw AI button
        ai_button_size = 80
        ai_button_margin = 20
        ai_button_rect = pygame.Rect(ai_button_margin, ai_button_margin * 2 + ai_button_size * 2, ai_button_size, ai_button_size)
        pygame.draw.circle(screen, (255, 0, 0), (ai_button_margin + ai_button_size // 2, ai_button_margin * 2 + ai_button_size * 2 + ai_button_size // 2), ai_button_size // 2)
    
        font = pygame.font.Font(None, 40)
        text_surface = font.render("AI", True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=(ai_button_margin + ai_button_size // 2, ai_button_margin * 2 + ai_button_size * 2 + ai_button_size // 2))
        screen.blit(text_surface, text_rect)

        if board.is_objective():
            pygame.display.flip()
            end = time.time()
            time.sleep(3)
            menu3(count, int(end-start))
            break
    

        # Event handling
        movement = None
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    movement = "up"             
                elif event.key == pygame.K_DOWN:
                    movement = "down"
                elif event.key == pygame.K_LEFT:
                    movement = "left"
                elif event.key == pygame.K_RIGHT:
                    movement = "right"
            elif event.type == pygame.MOUSEBUTTONDOWN:  
                mouse_pos = pygame.mouse.get_pos()
                if help_button_rect.collidepoint(mouse_pos):
                    movement = ai_move(board)   # Hint
                elif restart_button_rect.collidepoint(mouse_pos):
                    board = initial_board   # Restart button
                    count = 0
                    start = time.time()
                elif ai_button_rect.collidepoint(mouse_pos):
                    final_state_ai = a_star_search(initial_board, manhattan_dist)
                    states = final_state_ai.move_history
                    for state in states:
                        draw_board(state)
                        pygame.display.flip()
                        pygame.time.wait(500)
                    draw_board(board)


        if movement is not None:
            if movement == "up":
                if board.up() is not None:
                    board = board.up()
                    count += 1
            elif movement == "down":
                if board.down() is not None:
                    board = board.down()
                    count += 1
            elif movement == "right":
                if board.right() is not None:
                    board = board.right()
                    count += 1
            elif movement == "left":
                if board.left() is not None:
                    board = board.left()
                    count += 1
            
        pygame.display.flip()
    







def bfs(problem):
    mem_states = 1
    queue = [problem]
    visited = set() # to not visit the same state twice

    while queue:
        current = queue.pop(0)
        visited.add(current)

        if current.is_objective():
            # found the best solution
            return (current, mem_states)

        for child in current.children():
            # in this case the order is up, down, left, right
            if child not in visited: # avoid visiting the same state twice
                mem_states += 1
                queue.append(child)

    return None


    
def greedy_search(problem, heuristic):
    setattr(Board, "__lt__", lambda self, other: heuristic(self) < heuristic(other))
    states = [problem]
    visited = set()    

    while states:
        current = heapq.heappop(states)

        visited.add(current)

        if current.is_objective():
            # found the best solution
            return current

        for child in current.children():
            if child not in visited:
                heapq.heappush(states, child)

    return None


def a_star_search(problem, heuristic):
    return greedy_search(problem, lambda state: heuristic(state) + len(state.move_to_get) - 1)


def manhattan_dist(board):
    h = 0
    for piece in board.pieces:
        if (piece.row, piece.col, piece.color) not in board.target_locations:
            for row, col, color in board.target_locations:
                if piece.color == color:
                    h += abs(piece.row - row) + abs(piece.col - col)
    return h


def grey_slide(board):
    h = 0
    for piece in board.pieces:
        if (piece.row, piece.col, piece.color) not in board.target_locations:
            for row, col, color in board.target_locations:
                if color == piece.color:
                    if row == piece.row or col == piece.col:
                        h += 1
                    else:
                        h += 2
            for row, col in board.grey_positions:
                if col == piece.col or row == piece.row:
                    h += 1
                    
    return h


def ai_move(board):
    board.move_to_get = ""
    final_state = a_star_search(board, manhattan_dist)
    if final_state is None:
        return None

    first_movement = final_state.move_to_get.split()[0]
    if first_movement == "":
        return None

    return first_movement


