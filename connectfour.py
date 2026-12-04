from sys import argv
import pygame
from gamelogic import Board, DRAW, PLAYER1, PLAYER2


BEJ=pygame.Color("#e3c786")
BEJCERCGOL=pygame.Color("#e3c786b1")
ALBASTRU=pygame.Color("#346b94")
ROSU=pygame.Color("#c70909")
FUNDAL=pygame.Color("#000033")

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
        
        self.window_scale = 100
        self.header = 1
        self.margin = 10

        self.font=None
        self.screen=None

        self.window_header=self.header*self.window_scale
        self.window_width=width*self.window_scale 
        self.window_height=(height*self.window_scale+self.window_header)


    def initial_setup(self):
        pygame.init()
        pygame.display.set_caption("Connect Four")
        self.font=pygame.font.SysFont("Comic Sans MS", 36)
        self.screen=pygame.display.set_mode((self.window_width,self.window_height))
        self.screen.fill(BEJ)
        pygame.draw.rect(self.screen,FUNDAL,(0,0,self.window_width,self.window_header))

        for i in range (self.logic.width):
            for j in range (self.logic.height):
                pygame.draw.circle(self.screen, BEJCERCGOL,
                                   (i*self.window_scale+self.window_scale//2,
                                    j*self.window_scale+self.window_scale//2),
                                    self.window_scale/2-self.margin)

        pygame.display.update()

    def check_game_over(self):
        if self.logic.result==DRAW:
            print("Draw")
        elif self.logic.result is not None:
            print(f"A castigat playerul {self.logic.result}") 

    def run(self):
        clock = pygame.time.Clock()
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                # aici vor veni MOUSEBUTTONDOWN (click pe coloană) și MOUSEMOTION (previzualizare)

            # aici vei redesena ce ai nevoie (de exemplu self.draw_board())
            pygame.display.update()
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

    