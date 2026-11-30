# Розміри вікна та частота кадрів
WIDTH = 480
HEIGHT = 720
FPS = 60
TITLE = "Ухиляйся кульку!"

# Кольори (RGB)
BG_COLOR = (18, 22, 34)
BALL_COLOR = (64, 212, 255)
OBSTACLE_COLOR = (255, 82, 112)
TEXT_COLOR = (240, 244, 248)
ACCENT_COLOR = (120, 255, 160)

# Параметри кульки
BALL_RADIUS = 16
BALL_Y = 180          # Фіксована позиція по вертикалі (ілюзія руху вгору)
BALL_SPEED_X = 340    # Швидкість руху вліво/вправо (пікселів/сек)

# Параметри перешкод та світу
SCROLL_SPEED_START = 210
SCROLL_SPEED_MAX = 460
SPEED_INCREMENT = 6.0     # Прискорення за секунду
OBSTACLE_HEIGHT = 24
OBSTACLE_GAP = 125        # Ширина проходу між перешкодами
SPAWN_INTERVAL_START = 1.35
SPAWN_INTERVAL_MIN = 0.65