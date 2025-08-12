"""
Game Engine for Space Risk Game
Handles core game logic and state management
"""

import random
from constants import *
from territory import Territory
from player import Player

class GameEngine:
    def __init__(self):
        self.players = []
        self.territories = []
        self.current_player = 0
        self.current_phase = 0
        self.game_state = 'SETUP'  # SETUP, PLAYING, GAME_OVER
        self.dice_results = []
        self.selected_territory = None
        self.target_territory = None
        
        self.initialize_game()
        
    def initialize_game(self):
        """Initialize the game with players and territories"""
        self.create_players()
        self.create_territories()
        self.assign_territories()
        self.distribute_starting_troops()
        
    def create_players(self):
        """Create the initial players"""
        player_names = ['Human/UNEF', 'Kristang', 'Ruhar', 'Maxolhx']
        for i, name in enumerate(player_names):
            player = Player(i, name, FACTION_COLORS[i])
            self.players.append(player)
            
    def create_territories(self):
        """Create territories based on Expeditionary Force locations"""
        territory_data = [
            # Earth and nearby systems
            {'name': 'Earth', 'type': 'EARTH', 'x': 600, 'y': 400, 'connections': [1, 2, 3]},
            {'name': 'Luna Base', 'type': 'EARTH', 'x': 620, 'y': 380, 'connections': [0]},
            {'name': 'Mars Colony', 'type': 'EARTH', 'x': 580, 'y': 420, 'connections': [0]},
            {'name': 'Orbital Station', 'type': 'EARTH', 'x': 640, 'y': 400, 'connections': [0]},
            
            # Paradise system
            {'name': 'Paradise', 'type': 'PARADISE', 'x': 400, 'y': 300, 'connections': [5, 6, 7]},
            {'name': 'Paradise Moon', 'type': 'PARADISE', 'x': 420, 'y': 280, 'connections': [4]},
            {'name': 'Paradise Station', 'type': 'PARADISE', 'x': 380, 'y': 320, 'connections': [4]},
            {'name': 'Paradise Gateway', 'type': 'PARADISE', 'x': 400, 'y': 340, 'connections': [4]},
            
            # Kristang Space
            {'name': 'Kristang Homeworld', 'type': 'KRISTANG_SPACE', 'x': 200, 'y': 200, 'connections': [8, 9]},
            {'name': 'Kristang Outpost', 'type': 'KRISTANG_SPACE', 'x': 220, 'y': 180, 'connections': [8]},
            {'name': 'Kristang Shipyard', 'type': 'KRISTANG_SPACE', 'x': 180, 'y': 220, 'connections': [8]},
            
            # Ruhar Space
            {'name': 'Ruhar Homeworld', 'type': 'RUHAR_SPACE', 'x': 800, 'y': 200, 'connections': [11, 12]},
            {'name': 'Ruhar Research', 'type': 'RUHAR_SPACE', 'x': 820, 'y': 180, 'connections': [11]},
            {'name': 'Ruhar Military', 'type': 'RUHAR_SPACE', 'x': 780, 'y': 220, 'connections': [11]},
            
            # Maxolhx Space
            {'name': 'Maxolhx Core', 'type': 'MAXOLHX_SPACE', 'x': 500, 'y': 100, 'connections': [14, 15]},
            {'name': 'Maxolhx Fleet', 'type': 'MAXOLHX_SPACE', 'x': 520, 'y': 80, 'connections': [14]},
            {'name': 'Maxolhx Command', 'type': 'MAXOLHX_SPACE', 'x': 480, 'y': 120, 'connections': [14]},
            
            # Special locations
            {'name': 'Flying Dutchman', 'type': 'FLYING_DUTCHMAN', 'x': 600, 'y': 200, 'connections': [0, 4, 14]},
            {'name': 'Gateway', 'type': 'GATEWAY', 'x': 400, 'y': 500, 'connections': [4, 0]},
            {'name': 'ExForce Base', 'type': 'EXFORCE_BASE', 'x': 700, 'y': 500, 'connections': [0, 11]}
        ]
        
        for i, data in enumerate(territory_data):
            territory = Territory(
                id=i,
                name=data['name'],
                territory_type=data['type'],
                x=data['x'],
                y=data['y'],
                connections=data['connections']
            )
            self.territories.append(territory)
            
    def assign_territories(self):
        """Randomly assign territories to players"""
        territory_list = list(range(len(self.territories)))
        random.shuffle(territory_list)
        
        territories_per_player = len(territory_list) // len(self.players)
        for i, player in enumerate(self.players):
            start_idx = i * territories_per_player
            end_idx = start_idx + territories_per_player
            player_territories = territory_list[start_idx:end_idx]
            
            for territory_id in player_territories:
                territory = self.territories[territory_id]
                territory.owner = i
                territory.troops = 1
                player.territories.append(territory_id)
                
    def distribute_starting_troops(self):
        """Distribute starting troops to players"""
        for player in self.players:
            remaining_troops = STARTING_TROOPS
            while remaining_troops > 0:
                if player.territories:
                    territory_id = random.choice(player.territories)
                    territory = self.territories[territory_id]
                    territory.troops += 1
                    remaining_troops -= 1
                    
    def next_phase(self):
        """Move to the next game phase"""
        self.current_phase = (self.current_phase + 1) % len(PHASES)
        if self.current_phase == 0:  # New turn
            self.next_player()
            
    def next_player(self):
        """Move to the next player"""
        self.current_player = (self.current_player + 1) % len(self.players)
        self.give_reinforcements()
        
    def give_reinforcements(self):
        """Give reinforcements to current player"""
        player = self.players[self.current_player]
        reinforcements = max(3, len(player.territories) // 3)
        player.reinforcements = reinforcements
        
    def can_attack(self, from_territory, to_territory):
        """Check if an attack is valid"""
        if not from_territory or not to_territory:
            return False
            
        if from_territory.owner != self.current_player:
            return False
            
        if to_territory.owner == self.current_player:
            return False
            
        if from_territory.id not in to_territory.connections:
            return False
            
        if from_territory.troops <= 1:
            return False
            
        return True
        
    def attack(self, from_territory, to_territory):
        """Execute an attack between territories"""
        if not self.can_attack(from_territory, to_territory):
            return False
            
        # Roll dice for attack
        attacker_dice = min(3, from_territory.troops - 1)
        defender_dice = min(2, to_territory.troops)
        
        attacker_rolls = sorted([random.randint(1, 6) for _ in range(attacker_dice)], reverse=True)
        defender_rolls = sorted([random.randint(1, 6) for _ in range(defender_dice)], reverse=True)
        
        self.dice_results = {
            'attacker': attacker_rolls,
            'defender': defender_rolls
        }
        
        # Compare dice and determine casualties
        attacker_losses = 0
        defender_losses = 0
        
        for i in range(min(len(attacker_rolls), len(defender_rolls))):
            if attacker_rolls[i] > defender_rolls[i]:
                defender_losses += 1
            else:
                attacker_losses += 1
                
        # Apply casualties
        from_territory.troops -= attacker_losses
        to_territory.troops -= defender_losses
        
        # Check if territory is conquered
        if to_territory.troops <= 0:
            self.conquer_territory(from_territory, to_territory)
            
        return True
        
    def conquer_territory(self, from_territory, to_territory):
        """Conquer a territory after successful attack"""
        old_owner = to_territory.owner
        new_owner = from_territory.owner
        
        # Transfer ownership
        to_territory.owner = new_owner
        to_territory.troops = 1
        
        # Update player lists
        if old_owner >= 0:
            self.players[old_owner].territories.remove(to_territory.id)
        self.players[new_owner].territories.append(to_territory.id)
        
        # Move troops
        troops_to_move = from_territory.troops - 1
        if troops_to_move > 0:
            from_territory.troops -= troops_to_move
            to_territory.troops += troops_to_move
            
    def move_troops(self, from_territory, to_territory, count):
        """Move troops between territories"""
        if (from_territory.owner == self.current_player and 
            to_territory.owner == self.current_player and
            from_territory.id in to_territory.connections and
            from_territory.troops > count):
            
            from_territory.troops -= count
            to_territory.troops += count
            return True
        return False
        
    def add_reinforcements(self, territory, count):
        """Add reinforcements to a territory"""
        player = self.players[self.current_player]
        if (territory.owner == self.current_player and 
            count <= player.reinforcements and
            count > 0):
            
            territory.troops += count
            player.reinforcements -= count
            return True
        return False
        
    def check_winner(self):
        """Check if there's a winner"""
        active_players = [p for p in self.players if p.territories]
        if len(active_players) == 1:
            return active_players[0]
        return None
        
    def update(self):
        """Update game state"""
        winner = self.check_winner()
        if winner:
            self.game_state = 'GAME_OVER'
            
    def reset_game(self):
        """Reset the game to initial state"""
        self.__init__()
        
    def get_current_player(self):
        """Get the current player object"""
        return self.players[self.current_player]
        
    def get_territory_at_position(self, x, y):
        """Get territory at given screen position"""
        for territory in self.territories:
            if territory.is_point_inside(x, y):
                return territory
        return None
