"""
Constants and configuration for Space Risk Game
"""

# Window and display settings
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
FPS = 60

# Colors (space theme)
SPACE_BLACK = (0, 0, 0)
SPACE_DARK_BLUE = (10, 20, 40)
SPACE_BLUE = (30, 60, 120)
SPACE_LIGHT_BLUE = (60, 120, 200)
SPACE_GREEN = (0, 255, 0)
SPACE_RED = (255, 50, 50)
SPACE_YELLOW = (255, 255, 0)
SPACE_ORANGE = (255, 165, 0)
SPACE_PURPLE = (128, 0, 128)
SPACE_WHITE = (255, 255, 255)
SPACE_GRAY = (128, 128, 128)

# Game settings
MAX_PLAYERS = 4
STARTING_TROOPS = 20
CARDS_PER_TURN = 3
MIN_CARDS_FOR_BONUS = 3

# Territory types (based on Expeditionary Force locations)
TERRITORY_TYPES = {
    'EARTH': 'Earth',
    'PARADISE': 'Paradise',
    'KRISTANG_SPACE': 'Kristang Space',
    'RUHAR_SPACE': 'Ruhar Space',
    'THORANIN_SPACE': 'Thoranin Space',
    'MAXOLHX_SPACE': 'Maxolhx Space',
    'BURGERS_SPACE': 'Burgers Space',
    'FLYING_DUTCHMAN': 'Flying Dutchman',
    'GATEWAY': 'Gateway',
    'EXFORCE_BASE': 'ExForce Base'
}

# Faction colors
FACTION_COLORS = {
    0: SPACE_BLUE,      # Human/UNEF
    1: SPACE_RED,       # Kristang
    2: SPACE_GREEN,     # Ruhar
    3: SPACE_PURPLE     # Maxolhx
}

# Special units
SPECIAL_UNITS = {
    'SKIPPY': 'Skippy the AI',
    'FLYING_DUTCHMAN': 'Flying Dutchman',
    'EXFORCE_TROOPS': 'ExForce Troops',
    'ALIEN_LEGION': 'Alien Legion'
}

# Game phases
PHASES = [
    'REINFORCEMENT',
    'ATTACK',
    'FORTIFICATION'
]

# UI settings
BUTTON_HEIGHT = 40
BUTTON_WIDTH = 120
PANEL_WIDTH = 300
PANEL_PADDING = 10
