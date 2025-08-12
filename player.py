"""
Player class for Space Risk Game
Manages player state and resources
"""

from constants import *

class Player:
    def __init__(self, id, name, color):
        self.id = id
        self.name = name
        self.color = color
        self.territories = []
        self.reinforcements = 0
        self.cards = []
        self.is_eliminated = False
        
    def get_territory_count(self):
        """Get the number of territories owned"""
        return len(self.territories)
        
    def get_total_troops(self):
        """Get the total number of troops across all territories"""
        total = 0
        for territory_id in self.territories:
            # This would need access to the game engine to get actual territory objects
            # For now, return a placeholder
            total += 1
        return total
        
    def can_attack(self):
        """Check if player can make any attacks"""
        return len(self.territories) > 0 and not self.is_eliminated
        
    def can_fortify(self):
        """Check if player can fortify any territories"""
        return len(self.territories) > 1 and not self.is_eliminated
        
    def get_reinforcement_bonus(self):
        """Calculate reinforcement bonus based on territories"""
        # Base reinforcements
        base = max(3, len(self.territories) // 3)
        
        # Bonus for controlling entire regions (simplified)
        bonus = 0
        if len(self.territories) >= 10:
            bonus += 2
        if len(self.territories) >= 15:
            bonus += 3
            
        return base + bonus
        
    def add_card(self, card):
        """Add a card to player's hand"""
        self.cards.append(card)
        
    def remove_card(self, card):
        """Remove a card from player's hand"""
        if card in self.cards:
            self.cards.remove(card)
            
    def can_trade_cards(self):
        """Check if player can trade in cards for reinforcements"""
        return len(self.cards) >= MIN_CARDS_FOR_BONUS
        
    def trade_cards_for_reinforcements(self, cards_to_trade):
        """Trade cards for reinforcements"""
        if len(cards_to_trade) >= MIN_CARDS_FOR_BONUS:
            for card in cards_to_trade:
                if card in self.cards:
                    self.cards.remove(card)
            return len(cards_to_trade) * 2  # 2 reinforcements per card
        return 0
        
    def eliminate(self):
        """Mark player as eliminated"""
        self.is_eliminated = True
        self.territories.clear()
        self.reinforcements = 0
        
    def get_status_text(self):
        """Get formatted status text for this player"""
        status = "Active" if not self.is_eliminated else "Eliminated"
        return f"{self.name}: {status}\nTerritories: {len(self.territories)}\nReinforcements: {self.reinforcements}\nCards: {len(self.cards)}"
        
    def is_current_player(self, current_player_id):
        """Check if this is the current player"""
        return self.id == current_player_id
