import pygame
from settings import (
    WIDTH,
    HEIGHT,
    FPS,
    TITLE,
    BG_COLOR,
    TEXT_COLOR,
    ACCENT_COLOR,
    OBSTACLE_HEIGHT,
    SCROLL_SPEED_START,
    SCROLL_SPEED_MAX,
    SPEED_INCREMENT,
    SPAWN_INTERVAL_START,
    SPAWN_INTERVAL_MIN,
)
from entities import PlayerBall, ObstaclePair


class Game:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption(TITLE)
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("arial", 24, bold=True)
        self.small_font = pygame.font.SysFont("arial", 18)
        self.reset()

    def reset(self) -> None:
        self.ball = PlayerBall(WIDTH / 2)
        self.obstacles: list[ObstaclePair] = []
        self.scroll_speed = SCROLL_SPEED_START
        self.spawn_timer = 0.1
        self.spawn_interval = SPAWN_INTERVAL_START
        self.score = 0
        self.game_over = False

    def _update_difficulty(self, dt: float) -> None:
        self.scroll_speed = min(
            SCROLL_SPEED_MAX, self.scroll_speed + SPEED_INCREMENT * dt
        )
        progress = (self.scroll_speed - SCROLL_SPEED_START) / max(
            1.0, SCROLL_SPEED_MAX - SCROLL_SPEED_START
        )
        self.spawn_interval = SPAWN_INTERVAL_START - progress * (
            SPAWN_INTERVAL_START - SPAWN_INTERVAL_MIN
        )

    def _spawn_obstacle(self) -> None:
        # Перешкода з'являється за верхнім краєм екрана і рухається вниз назустріч кульці
        self.obstacles.append(ObstaclePair(y=-OBSTACLE_HEIGHT))

    def update(self, dt: float) -> None:
        if self.game_over:
            return

        keys = pygame.key.get_pressed()
        self.ball.update(dt, keys)
        self._update_difficulty(dt)

        self.spawn_timer -= dt
        if self.spawn_timer <= 0:
            self._spawn_obstacle()
            self.spawn_timer = self.spawn_interval

        active_obstacles: list[ObstaclePair] = []
        for obs in self.obstacles:
            obs.update(dt, self.scroll_speed)

            if self.ball.collides_with_rect(obs.left_rect) or self.ball.collides_with_rect(
                obs.right_rect
            ):
                self.game_over = True

            # Очко зараховується, коли перешкода опустилася нижче кульки
            if not obs.passed and obs.y > (self.ball.y + self.ball.radius):
                obs.passed = True
                self.score += 1

            if not obs.is_offscreen(HEIGHT):
                active_obstacles.append(obs)

        self.obstacles = active_obstacles

    def _draw_background_grid(self) -> None:
        step = 60
        offset = int((pygame.time.get_ticks() / 1000.0) * self.scroll_speed) % step
        grid_color = (28, 35, 52)
        for y in range(offset - step, HEIGHT + step, step):
            pygame.draw.line(self.screen, grid_color, (0, y), (WIDTH, y), 1)

    def draw(self) -> None:
        self.screen.fill(BG_COLOR)
        self._draw_background_grid()

        for obs in self.obstacles:
            obs.draw(self.screen)

        self.ball.draw(self.screen)

        score_surf = self.font.render(f"Рахунок: {self.score}", True, TEXT_COLOR)
        self.screen.blit(score_surf, (16, 14))

        hint_surf = self.small_font.render(
            "← / → або A / D — ухилятися", True, (150, 165, 190)
        )
        self.screen.blit(hint_surf, (16, 44))

        if self.game_over:
            over_surf = self.font.render("ЗІТКНЕННЯ!", True, (255, 110, 130))
            restart_surf = self.small_font.render(
                "Натисніть R або SPACE для перезапуску", True, ACCENT_COLOR
            )
            self.screen.blit(
                over_surf, over_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 16))
            )
            self.screen.blit(
                restart_surf,
                restart_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 18)),
            )

        pygame.display.flip()

    def run(self) -> None:
        running = True
        while running:
            dt = min(self.clock.tick(FPS) / 1000.0, 0.05)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN and self.game_over:
                    if event.key in (pygame.K_r, pygame.K_SPACE):
                        self.reset()

            self.update(dt)
            self.draw()

        pygame.quit()