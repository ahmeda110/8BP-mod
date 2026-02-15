import pygame

class Overlay:
    def __init__(self):
        pygame.init()
        pygame.font.init()

        info = pygame.display.Info()
        self.width = info.current_w
        self.height = info.current_h

        self.screen = pygame.display.set_mode(
            (self.width, self.height),
            pygame.NOFRAME | pygame.SRCALPHA
        )

        pygame.display.set_caption("8 Ball Pool Overlay")
        self.clock = pygame.time.Clock()

    def refresh(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
        self.screen.fill((0, 0, 0, 0))
        return True

    def draw_extended_line(self, x1, y1, x2, y2, color=(255, 0, 0), thickness=4):
        dx, dy = x2 - x1, y2 - y1
        if dx == 0 and dy == 0:
            return

        scale = 5000
        p1 = (int(x1 + scale * dx), int(y1 + scale * dy))
        p2 = (int(x1 - scale * dx), int(y1 - scale * dy))

        pygame.draw.line(self.screen, color, p1, p2, thickness)

    def display(self, fps=120):
        pygame.display.update()
        self.clock.tick(fps)
