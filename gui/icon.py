import pygame


class Icon:
    @staticmethod
    def mine(size=24):
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        cx, cy = size // 2, size // 2
        r = size // 3

        pygame.draw.circle(surface, (40, 40, 40), (cx, cy), r)
        for i in range(8):
            angle = i * 45
            x = cx + int(r * 0.9 * pygame.math.Vector2(1, 0).rotate(angle).x)
            y = cy + int(r * 0.9 * pygame.math.Vector2(1, 0).rotate(angle).y)
            pygame.draw.circle(surface, (40, 40, 40), (x, y), size // 12)
        for angle in range(0, 360, 90):
            ex = cx + int(r * 1.2 * pygame.math.Vector2(1, 0).rotate(angle).x)
            ey = cy + int(r * 1.2 * pygame.math.Vector2(1, 0).rotate(angle).y)
            pygame.draw.line(surface, (40, 40, 40), (cx, cy), (ex, ey), 2)
        return surface

    @staticmethod
    def flag(size=24):
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        cx = size // 2
        cy = size // 4

        pygame.draw.rect(surface, (100, 100, 100), (cx - 1, cy, 2, size - cy - 2))
        pygame.draw.polygon(surface, (220, 50, 50),
                           [(cx + 2, cy), (cx - 8, cy + 6), (cx + 2, cy + 12)])
        return surface

    @staticmethod
    def hidden(size=32):
        surface = pygame.Surface((size, size))
        surface.fill((150, 150, 150))
        pygame.draw.rect(surface, (200, 200, 200), (0, 0, size - 2, size - 2), 2)
        return surface

    @staticmethod
    def revealed(size=32):
        surface = pygame.Surface((size, size))
        surface.fill((220, 220, 220))
        return surface