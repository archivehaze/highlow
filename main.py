import pygame
from game import HighLowGame

pygame.init()
WIDTH, HEIGHT = 1200, 700
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("High-Low Game")

FONT = pygame.font.SysFont("arial", 22)

HIGHER_BUTTON = pygame.image.load("assets/higher_button.png")
LOWER_BUTTON = pygame.image.load("assets/lower_button.png")
HIGHER_IMG = pygame.transform.scale(HIGHER_BUTTON, (70, 40))
LOWER_IMG = pygame.transform.scale(LOWER_BUTTON, (70, 40))

CARD_W, CARD_H = 150, 200

GRID_ROWS = 3
GRID_COLS = 3

GRID_START_X = 300
GRID_START_Y = 25

GRID_X_SPACING = 170  # distance between columns
GRID_Y_SPACING = 225   # distance between rows

MESSAGE_LOG = []
MAX_MESSAGES = 20

CHAT_X = WIDTH - 300
CHAT_WIDTH = 300
CHAT_Y = 0
CHAT_HEIGHT = HEIGHT
FONT = pygame.font.SysFont("courier new", 17)

def log(msg):
    MESSAGE_LOG.append(msg)
    if len(MESSAGE_LOG) > 200:
        MESSAGE_LOG.pop(0)


game = HighLowGame(logger=log)

def get_pile_position(index):
    row = index // GRID_COLS
    col = index % GRID_COLS
    x = GRID_START_X + col * GRID_X_SPACING
    y = GRID_START_Y + row * GRID_Y_SPACING
    return x, y

def load_card_image(card):
    img = pygame.image.load(card.image).convert_alpha()
    image = pygame.transform.scale(img, (CARD_W, CARD_H))
    border = 3

    # create new surface with border
    bordered = pygame.Surface(
        (CARD_W + border*2, CARD_H + border*2),
        pygame.SRCALPHA
    )

    # fill border area black
    pygame.draw.rect(bordered, (0, 0, 0), bordered.get_rect())

    # blit card image inside
    bordered.blit(image, (border, border))

    return bordered


def draw_window(hovered_pile=None):
    WIN.fill(("#B0D9B0"))

    for i in range(9):
        pile = game.piles[i]
        x, y = get_pile_position(i)

        
        if pile: 
            card = pile[-1]
            card_img = load_card_image(card)
            WIN.blit(card_img, (x, y))
            if hovered_pile == i:
                WIN.blit(HIGHER_IMG, (x + 0.3*CARD_W, y + 15))
                WIN.blit(LOWER_IMG, (x + 0.3*CARD_W, y + (CARD_H - 50)))
        else:
            DEAD_CARD = pygame.transform.scale(pygame.image.load("assets/dead_pile.jpg"), (CARD_W, CARD_H))
            border = 3

            # create new surface with border
            bordered = pygame.Surface(
                (CARD_W + border*2, CARD_H + border*2),
                pygame.SRCALPHA
            )

            # fill border area black
            pygame.draw.rect(bordered, (0, 0, 0), bordered.get_rect())

            # blit card image inside
            bordered.blit(DEAD_CARD, (border, border))
            WIN.blit(bordered, (x, y))
    
    draw_chat(WIN)

    pygame.display.update()

def get_hovered_pile(mouse_pos):
    mx, my = mouse_pos
    for i in range(9):
        x, y = get_pile_position(i)
        if x <= mx <= x + CARD_W and y <= my <= y + CARD_H:
            return i
    return None


def clicked_arrow(pile_index, mouse_pos):
    mx, my = mouse_pos
    x, y = get_pile_position(pile_index)

    higher_x = x + (0.2 * CARD_W)
    higher_y = y + 15
    lower_x = x + (0.2 * CARD_W)
    lower_y = y + (CARD_H - 50)

    btn_w, btn_h = 60, 40

    if higher_x <= mx <= higher_x + btn_w and higher_y <= my <= higher_y + btn_h:
        return "higher"

    if lower_x <= mx <= lower_x + btn_w and lower_y <= my <= lower_y + btn_h:
        return "lower"

    return None

def draw_chat(surface):
    # Panel background
    pygame.draw.rect(surface, (230, 230, 230), (CHAT_X, CHAT_Y, CHAT_WIDTH, CHAT_HEIGHT))

    # Border line
    pygame.draw.line(surface, (0, 0, 0), (CHAT_X, 0), (CHAT_X, HEIGHT), 2)

    # Determine which messages to show
    visible_messages = MESSAGE_LOG[-MAX_MESSAGES:]

    y = 10
    for msg in visible_messages:
        text_surface = FONT.render(msg, True, (0, 0, 0))
        surface.blit(text_surface, (CHAT_X + 10, y))
        y += 24



def main():
    clock = pygame.time.Clock()
    run = True
    
    while run:
        clock.tick(60)
        mouse_pos = pygame.mouse.get_pos()
        hovered_pile = get_hovered_pile(mouse_pos)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if hovered_pile is not None:
                    prediction = clicked_arrow(hovered_pile, mouse_pos)
                    if prediction:
                        game.guess(hovered_pile, prediction)
                        if game.game_over():
                            log("Game Over!")
                            run = False

        draw_window(hovered_pile)

    pygame.quit()

if __name__ == "__main__":
    main()