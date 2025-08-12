"""
UI Manager for Space Risk Game
Handles all user interface elements and rendering
"""

import pygame
from constants import *

class Button:
    def __init__(self, x, y, width, height, text, color, hover_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.current_color = color
        self.hovered = False
        
    def handle_event(self, event_pos):
        """Handle mouse events for this button"""
        if self.rect.collidepoint(event_pos):
            self.hovered = True
            self.current_color = self.hover_color
            return True
        else:
            self.hovered = False
            self.current_color = self.color
            return False
            
    def render(self, screen, font):
        """Render the button"""
        pygame.draw.rect(screen, self.current_color, self.rect)
        pygame.draw.rect(screen, SPACE_WHITE, self.rect, 2)
        
        if font:
            text_surface = font.render(self.text, True, SPACE_BLACK)
            text_rect = text_surface.get_rect(center=self.rect.center)
            screen.blit(text_surface, text_rect)

class UIManager:
    def __init__(self, screen, game_engine):
        self.screen = screen
        self.game_engine = game_engine
        self.font = pygame.font.Font(None, 24)
        self.large_font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 18)
        
        # Create UI buttons
        self.create_buttons()
        
        # UI state
        self.hovered_territory = None
        self.selected_territory = None
        self.show_info_panel = False
        
    def create_buttons(self):
        """Create all UI buttons"""
        button_y = WINDOW_HEIGHT - BUTTON_HEIGHT - 10
        
        self.next_phase_btn = Button(
            WINDOW_WIDTH - PANEL_WIDTH + PANEL_PADDING,
            button_y,
            BUTTON_WIDTH,
            BUTTON_HEIGHT,
            "Next Phase",
            SPACE_BLUE,
            SPACE_LIGHT_BLUE
        )
        
        self.attack_btn = Button(
            WINDOW_WIDTH - PANEL_WIDTH + PANEL_WIDTH - BUTTON_WIDTH - PANEL_PADDING,
            button_y,
            BUTTON_WIDTH,
            BUTTON_HEIGHT,
            "Attack",
            SPACE_RED,
            SPACE_ORANGE
        )
        
        self.fortify_btn = Button(
            WINDOW_WIDTH - PANEL_WIDTH + PANEL_PADDING,
            button_y - BUTTON_HEIGHT - 5,
            BUTTON_WIDTH,
            BUTTON_HEIGHT,
            "Fortify",
            SPACE_GREEN,
            SPACE_LIGHT_BLUE
        )
        
        self.end_turn_btn = Button(
            WINDOW_WIDTH - PANEL_WIDTH + PANEL_WIDTH - BUTTON_WIDTH - PANEL_PADDING,
            button_y - BUTTON_HEIGHT - 5,
            BUTTON_WIDTH,
            BUTTON_HEIGHT,
            "End Turn",
            SPACE_PURPLE,
            SPACE_LIGHT_BLUE
        )
        
    def handle_click(self, pos):
        """Handle mouse clicks"""
        # Check button clicks
        if self.next_phase_btn.handle_event(pos):
            self.game_engine.next_phase()
        elif self.attack_btn.handle_event(pos):
            self.handle_attack_click()
        elif self.fortify_btn.handle_event(pos):
            self.handle_fortify_click()
        elif self.end_turn_btn.handle_event(pos):
            self.game_engine.next_player()
            
        # Check territory clicks
        territory = self.game_engine.get_territory_at_position(pos[0], pos[1])
        if territory:
            self.handle_territory_click(territory)
            
    def handle_territory_click(self, territory):
        """Handle clicks on territories"""
        current_player = self.game_engine.get_current_player()
        
        if self.game_engine.current_phase == 0:  # Reinforcement phase
            if territory.owner == current_player.id:
                self.game_engine.add_reinforcements(territory, 1)
        elif self.game_engine.current_phase == 1:  # Attack phase
            if not self.selected_territory:
                if territory.owner == current_player.id and territory.troops > 1:
                    self.selected_territory = territory
                    territory.selected = True
            else:
                if territory.id != self.selected_territory.id:
                    if self.game_engine.attack(self.selected_territory, territory):
                        self.selected_territory.selected = False
                        self.selected_territory = None
                else:
                    # Deselect
                    territory.selected = False
                    self.selected_territory = None
        elif self.game_engine.current_phase == 2:  # Fortification phase
            if not self.selected_territory:
                if territory.owner == current_player.id and territory.troops > 1:
                    self.selected_territory = territory
                    territory.selected = True
            else:
                if territory.id != self.selected_territory.id:
                    if self.game_engine.move_troops(self.selected_territory, territory, 1):
                        self.selected_territory.selected = False
                        self.selected_territory = None
                else:
                    # Deselect
                    territory.selected = False
                    self.selected_territory = None
                    
    def handle_attack_click(self):
        """Handle attack button click"""
        if self.selected_territory and self.game_engine.target_territory:
            self.game_engine.attack(self.selected_territory, self.game_engine.target_territory)
            
    def handle_fortify_click(self):
        """Handle fortify button click"""
        if self.selected_territory and self.game_engine.target_territory:
            self.game_engine.move_troops(self.selected_territory, self.game_engine.target_territory, 1)
            
    def render(self):
        """Render all UI elements"""
        self.render_game_board()
        self.render_ui_panels()
        self.render_buttons()
        self.render_game_info()
        
    def render_game_board(self):
        """Render the game board with territories and connections"""
        # Render territory connections first (so they appear behind territories)
        for territory in self.game_engine.territories:
            territory.render_connections(self.screen, self.game_engine.territories)
            
        # Render territories
        for territory in self.game_engine.territories:
            territory.render(self.screen, self.font)
            
    def render_ui_panels(self):
        """Render UI panels"""
        # Right panel
        panel_rect = pygame.Rect(WINDOW_WIDTH - PANEL_WIDTH, 0, PANEL_WIDTH, WINDOW_HEIGHT)
        pygame.draw.rect(self.screen, SPACE_DARK_BLUE, panel_rect)
        pygame.draw.rect(self.screen, SPACE_LIGHT_BLUE, panel_rect, 2)
        
        # Game phase indicator
        current_phase = PHASES[self.game_engine.current_phase]
        phase_text = self.large_font.render(f"Phase: {current_phase}", True, SPACE_WHITE)
        self.screen.blit(phase_text, (WINDOW_WIDTH - PANEL_WIDTH + PANEL_PADDING, 20))
        
        # Current player info
        current_player = self.game_engine.get_current_player()
        player_text = self.font.render(f"Current: {current_player.name}", True, SPACE_WHITE)
        self.screen.blit(player_text, (WINDOW_WIDTH - PANEL_WIDTH + PANEL_PADDING, 60))
        
        # Player stats
        y_offset = 100
        for player in self.game_engine.players:
            if not player.is_eliminated:
                color = player.color
                pygame.draw.circle(self.screen, color, (WINDOW_WIDTH - PANEL_WIDTH + 20, y_offset + 10), 8)
                
                status_text = self.small_font.render(
                    f"{player.name}: {len(player.territories)} territories, {player.reinforcements} reinforcements",
                    True, SPACE_WHITE
                )
                self.screen.blit(status_text, (WINDOW_WIDTH - PANEL_WIDTH + 35, y_offset))
                y_offset += 30
                
    def render_buttons(self):
        """Render all UI buttons"""
        self.next_phase_btn.render(self.screen, self.font)
        self.attack_btn.render(self.screen, self.font)
        self.fortify_btn.render(self.screen, self.font)
        self.end_turn_btn.render(self.screen, self.font)
        
    def render_game_info(self):
        """Render additional game information"""
        # Selected territory info
        if self.selected_territory:
            info_text = self.selected_territory.get_info_text()
            lines = info_text.split('\n')
            y_offset = 200
            for line in lines:
                text_surface = self.small_font.render(line, True, SPACE_WHITE)
                self.screen.blit(text_surface, (WINDOW_WIDTH - PANEL_WIDTH + PANEL_PADDING, y_offset))
                y_offset += 20
                
        # Dice results
        if self.game_engine.dice_results:
            dice_text = "Dice Results:"
            y_offset = 350
            self.screen.blit(self.small_font.render(dice_text, True, SPACE_WHITE),
                           (WINDOW_WIDTH - PANEL_WIDTH + PANEL_PADDING, y_offset))
            y_offset += 20
            
            if 'attacker' in self.game_engine.dice_results:
                attacker_text = f"Attacker: {self.game_engine.dice_results['attacker']}"
                self.screen.blit(self.small_font.render(attacker_text, True, SPACE_WHITE),
                               (WINDOW_WIDTH - PANEL_WIDTH + PANEL_PADDING, y_offset))
                y_offset += 20
                
            if 'defender' in self.game_engine.dice_results:
                defender_text = f"Defender: {self.game_engine.dice_results['defender']}"
                self.screen.blit(self.small_font.render(defender_text, True, SPACE_WHITE),
                               (WINDOW_WIDTH - PANEL_WIDTH + PANEL_PADDING, y_offset))
                
        # Game over screen
        if self.game_engine.game_state == 'GAME_OVER':
            winner = self.game_engine.check_winner()
            if winner:
                overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
                overlay.set_alpha(128)
                overlay.fill(SPACE_BLACK)
                self.screen.blit(overlay, (0, 0))
                
                winner_text = self.large_font.render(f"{winner.name} Wins!", True, SPACE_YELLOW)
                text_rect = winner_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
                self.screen.blit(winner_text, text_rect)
                
                restart_text = self.font.render("Press R to restart", True, SPACE_WHITE)
                restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 50))
                self.screen.blit(restart_text, restart_rect)
