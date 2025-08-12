"""
Territory class for Space Risk Game
Represents individual territories and their properties
"""

try:
    import pygame
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False
    
from constants import *

class Territory:
    def __init__(self, id, name, territory_type, x, y, connections):
        self.id = id
        self.name = name
        self.territory_type = territory_type
        self.x = x
        self.y = y
        self.connections = connections
        self.owner = -1  # -1 means unowned
        self.troops = 0
        self.radius = 25
        self.selected = False
        self.hovered = False
        
    def is_point_inside(self, x, y):
        """Check if a point is inside this territory"""
        distance = ((x - self.x) ** 2 + (y - self.y) ** 2) ** 0.5
        return distance <= self.radius
        
    def get_color(self):
        """Get the color based on owner and selection state"""
        if self.selected:
            return SPACE_YELLOW
        elif self.hovered:
            return SPACE_ORANGE
        elif self.owner >= 0:
            return FACTION_COLORS[self.owner]
        else:
            return SPACE_GRAY
            
    def get_border_color(self):
        """Get the border color"""
        if self.selected:
            return SPACE_WHITE
        elif self.hovered:
            return SPACE_YELLOW
        else:
            return SPACE_BLACK
            
    def render(self, screen, font):
        """Render the territory on screen"""
        # Draw territory circle
        color = self.get_color()
        border_color = self.get_border_color()
        
        pygame.draw.circle(screen, color, (self.x, self.y), self.radius)
        pygame.draw.circle(screen, border_color, (self.x, self.y), self.radius, 3)
        
        # Draw territory name
        if font:
            text_surface = font.render(self.name, True, SPACE_WHITE)
            text_rect = text_surface.get_rect(center=(self.x, self.y - self.radius - 15))
            screen.blit(text_surface, text_rect)
            
        # Draw troop count
        if font:
            troop_text = str(self.troops)
            troop_surface = font.render(troop_text, True, SPACE_BLACK)
            troop_rect = troop_surface.get_rect(center=(self.x, self.y))
            screen.blit(troop_surface, troop_rect)
            
    def render_connections(self, screen, territories):
        """Render connections to other territories"""
        if not PYGAME_AVAILABLE:
            return
            
        for connection_id in self.connections:
            if connection_id < len(territories):
                target = territories[connection_id]
                color = SPACE_LIGHT_BLUE if self.owner == target.owner else SPACE_GRAY
                pygame.draw.line(screen, color, (self.x, self.y), (target.x, target.y), 2)
                
    def get_info_text(self):
        """Get formatted information text for this territory"""
        owner_name = "Unowned" if self.owner < 0 else f"Player {self.owner + 1}"
        return f"{self.name}\nType: {self.territory_type}\nOwner: {owner_name}\nTroops: {self.troops}"
        
    def can_attack(self, target_territory):
        """Check if this territory can attack the target"""
        if self.owner < 0 or target_territory.owner < 0:
            return False
        if self.owner == target_territory.owner:
            return False
        if target_territory.id not in self.connections:
            return False
        if self.troops <= 1:
            return False
        return True
        
    def can_reinforce(self, player_id):
        """Check if this territory can receive reinforcements"""
        return self.owner == player_id
        
    def can_move_troops_to(self, target_territory, player_id):
        """Check if troops can be moved to target territory"""
        if self.owner != player_id or target_territory.owner != player_id:
            return False
        if target_territory.id not in self.connections:
            return False
        if self.troops <= 1:
            return False
        return True
