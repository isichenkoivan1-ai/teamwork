# Розміри вікна та частота кадрів
WIDTH = 480
HEIGHT = 720
FPS = 60
TITLE = "Ухиляйся кулькою!"

# Кольори (RGB)
BG_COLOR = (18, 22, 34)
BALL_COLOR = (64, 212, 255)
OBSTACLE_COLOR = (255, 82, 112)
TEXT_COLOR = (240, 244, 248)
ACCENT_COLOR = (120, 255, 160)

# Параметри кульки
BALL_RADIUS = 16
BALL_Y = HEIGHT - 150  # Кулька внизу екрана, летить "угору"
BALL_SPEED_X = 340

# Параметри перешкод та світу
SCROLL_SPEED_START = 240
SCROLL_SPEED_MAX = 500
SPEED_INCREMENT = 6.0
OBSTACLE_HEIGHT = 24
OBSTACLE_GAP = 130
SPAWN_INTERVAL_START = 1.35
SPAWN_INTERVAL_MIN = 0.65