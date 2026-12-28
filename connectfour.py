from sys import argv
import pygame
from setup_window import ask_config
from gamelogic import Board, DRAW, PLAYER1, PLAYER2


FUNDAL = pygame.Color("#000000") 
TABLA = pygame.Color("#e3c786")
GAURA = pygame.Color("#c0a872") 
GAURA_UMBRA = pygame.Color("#8f7f58")  
BEJ = pygame.Color("#e3c786")
ROSU = pygame.Color("#c70909")
TEXT = pygame.Color("#ffffff")
ALBASTRU=pygame.Color("#528fbe")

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

        pygame.init()
        info = pygame.display.Info()
        max_w = int(info.current_w * 0.85)
        max_h = int(info.current_h * 0.85)

        self.padding = 30 
        self.header_height = 70 

        max_cell_w = (max_w - 2 * self.padding) // width
        max_cell_h = (max_h - self.header_height - 2 * self.padding) // (height + 1)
        self.cell_size = max(20, min(100, max_cell_w, max_cell_h))
        
        self.margin = 10  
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
        self.animation = None
        self.drop_speed = 20


    def initial_setup(self):
        pygame.display.set_caption("Connect Four")
        self.font=pygame.font.SysFont("Segoe UI", 36)
        self.screen=pygame.display.set_mode((self.window_width,self.window_height))

    def cell_center(self, row, col):
        x = self.board_x + col * self.cell_size + self.cell_size // 2
        y = self.board_y + row * self.cell_size + self.cell_size // 2
        return x, y

    def selector_center(self):
        x = self.board_x + self.selected_col * self.cell_size + self.cell_size // 2
        y = self.board_y - self.selector_height // 2
        return x, y

    def column_from_x(self, x):
        if not self.board_x <= x < self.board_x + self.board_w:
            return None
        return (x - self.board_x) // self.cell_size

    def status_text(self):
        result = self.logic.result if self.animation is None else None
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
        if self.logic.result is not None or self.animation is not None:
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
                a = self.animation
                if a is not None and a["row"] == row and a["col"] == col:
                    piece = None
                if piece is None:
                    self.draw_empty_slot(cx, cy, radius)
                else:
                    pygame.draw.circle(self.screen, color_player[piece], (cx, cy), radius)

    def draw(self):
        self.screen.fill(FUNDAL)
        self.draw_header()
        self.draw_selector()
        self.draw_board()
        self.draw_falling_piece()
        pygame.display.update()

    def drop_piece(self):
        if self.animation is not None or self.logic.result is not None:
            return
        if self.logic.board[0][self.selected_col] is not None:
            return
        col = self.selected_col
        player = self.current_player
        row = self.logic.move(col, player)
        self.animation = {"row": row, "col": col, "player": player,
                    "x": self.cell_center(row, col)[0],
                    "y": self.selector_center()[1],
                    "target_y": self.cell_center(row, col)[1]}

    def update_animation(self):
        a = self.animation
        if a is None:
            return
        a["y"] += self.drop_speed
        if a["y"] >= a["target_y"]:
            self.animation = None
            self.current_player = PLAYER2 if a["player"] == PLAYER1 else PLAYER1

    def draw_falling_piece(self):
        a = self.animation
        if a is None:
            return
        radius = self.cell_size // 2 - self.margin
        pygame.draw.circle(self.screen, color_player[a["player"]], (a["x"], int(a["y"])), radius)

    def handle_key(self, key):
        if key == pygame.K_r:
            self.reset_game()
            return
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
                elif event.type == pygame.MOUSEMOTION:
                    col = self.column_from_x(event.pos[0])
                    if col is not None:
                        self.selected_col = col
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    col = self.column_from_x(event.pos[0])
                    if col is not None:
                        self.selected_col = col
                        self.drop_piece()

            self.update_animation()
            self.draw()
            clock.tick(60)

        pygame.quit()

    def reset_game(self):
        self.logic = Board(self.logic.width, self.logic.height, self.logic.win_condition)
        self.selected_col = 0
        self.current_player = PLAYER1
        self.animation = None
        

        

if __name__ == "__main__":
    if len(argv) == 1:
        config = ask_config()
        if config is None:
            exit(0)  # utilizatorul a inchis fereastra din X
        width, height, win_condition = config
    else:
        try:
            width, height, win_condition = readInput(argv)
        except ValueError as e:
            print(e)
            exit(1)

    try:
        game = ConnectFour(width, height, win_condition)
    except ValueError as e:
        print(e)
        exit(1)

    game.initial_setup()
    game.run()

    