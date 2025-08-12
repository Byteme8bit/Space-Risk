#!/usr/bin/env python3
"""
Space Risk Game - Expeditionary Force Edition
A space-themed Risk game inspired by Craig Alanson's Expeditionary Force series
"""

import pygame
import sys
import random
from game_engine import GameEngine
from ui_manager import UIManager
from constants import *

class SpaceRiskGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Space Risk - Expeditionary Force Edition")
        self.clock = pygame.time.Clock()
        
        self.game_engine = GameEngine()
        self.ui_manager = UIManager(self.screen, self.game_engine)
        
        self.running = True
        
    def run(self):
        """Main game loop"""
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)
            
    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self.handle_mouse_click(event.pos)
            elif event.type == pygame.KEYDOWN:
                self.handle_key_press(event.key)
                
    def handle_mouse_click(self, pos):
        """Handle mouse click events"""
        self.ui_manager.handle_click(pos)
        
    def handle_key_press(self, key):
        """Handle keyboard events"""
        if key == pygame.K_ESCAPE:
            self.running = False
        elif key == pygame.K_SPACE:
            self.game_engine.next_phase()
        elif key == pygame.K_r:
            self.game_engine.reset_game()
            
    def update(self):
        """Update game state"""
        self.game_engine.update()
        
    def render(self):
        """Render the game"""
        self.screen.fill(SPACE_BLACK)
        self.ui_manager.render()
        pygame.display.flip()
        
    def cleanup(self):
        """Clean up resources"""
        pygame.quit()
        sys.exit()

def main():
    """Main function"""
    game = SpaceRiskGame()
    try:
        game.run()
    finally:
        game.cleanup()

if __name__ == "__main__":
    main()
