import math
import random
import pygame
from settings import (
    WIDTH,
    BALL_RADIUS,
    BALL_Y,
    BALL_SPEED_X,
    BALL_COLOR,
    OBSTACLE_COLOR,
    OBSTACLE_HEIGHT,
    OBSTACLE_GAP,
)


class PlayerBall:
    """Кулька, що рухається вгору (світ зміщується вниз) та ухиляється по горизонталі."""

    def __init__(self, x: float) -> None:
        self.x = x
        self.y = float(BALL_Y)
        self.radius = BALL_RADIUS
        self.speed_x = BALL_SPEED_X

    def update(self, dt: float, keys: pygame.key.ScancodeWrapper) -> None:
        direction = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            direction -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            direction += 1

        self.x += direction * self.speed_x * dt
        self.x = max(self.radius, min(WIDTH - self.radius, self.x))

    def collides_with_rect(self, rect: pygame.Rect) -> bool:
        """Точна перевірка зіткнення кола з прямокутником."""
        closest_x = max(rect.left, min(self.x, rect.right))
        closest_y = max(rect.top, min(self.y, rect.bottom))
        dx = self.x - closest_x
        dy = self.y - closest_y
        return (dx * dx + dy * dy) < (self.radius * self.radius)

    def draw(self, surface: pygame.Surface) -> None:
        pygame.draw.circle(
            surface,
            BALL_COLOR,
            (int(self.x), int(self.y)),
            self.radius,
        )


class ObstaclePair:
    """Пара лівої та правої перешкод з проходом для ухиляння."""

    def __init__(self, y: float, gap_width: int = OBSTACLE_GAP) -> None:
        self.y = y
        self.height = OBSTACLE_HEIGHT
        min_gap_x = 30
        max_gap_x = max(min_gap_x + 10, WIDTH - gap_width - 30)
        self.gap_x = random.randint(min_gap_x, max_gap_x)
        self.gap_width = gap_width
        self.passed = False

    @property
    def left_rect(self) -> pygame.Rect:
        return pygame.Rect(0, int(self.y), self.gap_x, self.height)

    @property
    def right_rect(self) -> pygame.Rect:
        right_x = self.gap_x + self.gap_width
        right_w = max(0, WIDTH - right_x)
        return pygame.Rect(right_x, int(self.y), right_w, self.height)

    def update(self, dt: float, scroll_speed: float) -> None:
        # Перешкоди рухаються вниз, створюючи ефект підйому кульки вгору
        self.y += scroll_speed * dt

    def is_offscreen(self, screen_height: int) -> bool:
        return self.y > screen_height + self.height

    def draw(self, surface: pygame.Surface) -> None:
        pygame.draw.rect(surface, OBSTACLE_COLOR, self.left_rect, border_radius=4)
        if self.right_rect.width > 0:
            pygame.draw.rect(surface, OBSTACLE_COLOR, self.right_rect, border_radius=4)