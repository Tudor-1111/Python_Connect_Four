from sys import argv
import pygame
from gamelogic import Board, DRAW, PLAYER1, PLAYER2


FUNDAL = pygame.Color("#000033") 
TABLA = pygame.Color("#e3c786")
GAURA = pygame.Color("#c0a872") 
GAURA_UMBRA = pygame.Color("#8f7f58")  
BEJ = pygame.Color("#e3c786")
ROSU = pygame.Color("#c70909")
TEXT = pygame.Color("#ffffff")
ALBASTRU=pygame.Color("#346b94")

color_player={PLAYER1: ALBASTRU, PLAYER2: ROSU}

def readInput (argv):
    
    size=len(argv)
    if size<3 or size>4:
        raise ValueError("Wrong number of parameters")

    try: 
        width=int(argv[1])
        height=int(argv[2])
    except ValueError:
        raise ValueError("Only integers allowed for width and height")

    win_condition=4
    if size==4:
        try:
            win_condition=int(argv[3])
        except ValueError:
            raise ValueError("Only integers allowed for number of dots needed to connect in order to win") 
    
    return width,height,win_condition

class ConnectFour:

    def __init__ (self, width, height, win_condition):
        self.logic = Board(width, height, win_condition)

        self.cell_size = 100 
        self.margin = 10  
        self.padding = 30 
        self.header_height = 70 
        self.selector_height = self.cell_size 
        self.board_radius = 15
        self.hole_depth = 4 

        self.board_w = width * self.cell_size
        self.board_h = height * self.cell_size
        self.board_x = self.padding
        self.board_y = self.padding + self.header_height + self.selector_height
        self.window_width = self.board_w + 2 * self.padding
        self.window_height = self.board_y + self.board_h + self.padding

        self.font = None
        self.screen = None
        self.selected_col = 0
        self.current_player = PLAYER1


    def initial_setup(self):
        pygame.init()
        pygame.display.set_caption("Connect Four")
        self.font=pygame.font.SysFont("Comic Sans MS", 36)
        self.screen=pygame.display.set_mode((self.window_width,self.window_height))

    def cell_center(self, row, col):
        x = self.board_x + col * self.cell_size + self.cell_size // 2
        y = self.board_y + row * self.cell_size + self.cell_size // 2
        return x, y

    def selector_center(self):
        x = self.board_x + self.selected_col * self.cell_size + self.cell_size // 2
        y = self.board_y - self.selector_height // 2
        return x, y

    def status_text(self):
        result = self.logic.result
        if result == DRAW:
            return "Remiza!", TEXT
        if result is not None:
            return f"Jucator {result} a castigat!", color_player[result]
        return f"Tura: Jucator {self.current_player}", color_player[self.current_player]

    def draw_header(self):
        text, color = self.status_text()
        surface = self.font.render(text, True, color)
        rect = surface.get_rect(center=(self.window_width // 2,
                                        self.padding + self.header_height // 2))
        self.screen.blit(surface, rect)

    def draw_selector(self):
        if self.logic.result is not None:
            return
        radius = self.cell_size // 2 - self.margin
        pygame.draw.circle(self.screen, color_player[self.current_player],
                           self.selector_center(), radius)

    def draw_empty_slot(self, cx, cy, radius):
        pygame.draw.circle(self.screen, GAURA_UMBRA, (cx, cy), radius)
        d = self.hole_depth
        pygame.draw.circle(self.screen, GAURA, (cx, cy + d), radius - d)

    def draw_board(self):
        pygame.draw.rect(self.screen, TABLA,
                         (self.board_x, self.board_y, self.board_w, self.board_h),
                         border_radius=self.board_radius)
        radius = self.cell_size // 2 - self.margin
        for row in range(self.logic.height):
            for col in range(self.logic.width):
                cx, cy = self.cell_center(row, col)
                piece = self.logic.board[row][col]
                if piece is None:
                    self.draw_empty_slot(cx, cy, radius)
                else:
                    pygame.draw.circle(self.screen, color_player[piece], (cx, cy), radius)

    def draw(self):
        self.screen.fill(FUNDAL)
        self.draw_header()
        self.draw_selector()
        self.draw_board()
        pygame.display.update()

    def drop_piece(self):
        if self.logic.board[0][self.selected_col] is not None:
            return
        self.logic.move(self.selected_col, self.current_player)
        self.current_player = PLAYER2 if self.current_player == PLAYER1 else PLAYER1

    def handle_key(self, key):
        if self.logic.result is not None:
            return
        if key == pygame.K_LEFT:
            self.selected_col = max(0, self.selected_col - 1)
        elif key == pygame.K_RIGHT:
            self.selected_col = min(self.logic.width - 1, self.selected_col + 1)
        elif key in (pygame.K_DOWN, pygame.K_SPACE, pygame.K_RETURN):
            self.drop_piece()

    def run(self):
        clock = pygame.time.Clock()
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    self.handle_key(event.key)

            self.draw()
            clock.tick(60)

        pygame.quit()
        

        

if __name__=="__main__":
    try:
        width,height,win_condition=readInput(argv)
        game=ConnectFour(width,height,win_condition)
    except ValueError as e:
        print(e)
        exit(1)

    game.initial_setup()
    game.run()

    