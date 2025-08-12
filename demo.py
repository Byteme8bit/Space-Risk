#!/usr/bin/env python3
"""
Demo script for Space Risk Game
Shows game structure and features without requiring pygame
"""

from constants import *
from player import Player
from territory import Territory
from game_engine import GameEngine

def demo_game_structure():
    """Demonstrate the game structure and features"""
    print("🚀 Space Risk - Expeditionary Force Edition")
    print("=" * 60)
    
    # Show territory types
    print("\n📍 Territory Types:")
    for key, value in TERRITORY_TYPES.items():
        print(f"  • {key}: {value}")
    
    # Show faction colors
    print("\n🎨 Faction Colors:")
    faction_names = ['Human/UNEF', 'Kristang', 'Ruhar', 'Maxolhx']
    for i, name in enumerate(faction_names):
        color_name = "Blue" if i == 0 else "Red" if i == 1 else "Green" if i == 2 else "Purple"
        print(f"  • {name}: {color_name}")
    
    # Show special units
    print("\n⚔️ Special Units:")
    for key, value in SPECIAL_UNITS.items():
        print(f"  • {key}: {value}")
    
    # Show game phases
    print("\n🔄 Game Phases:")
    for i, phase in enumerate(PHASES):
        print(f"  {i+1}. {phase}")
    
    # Create a sample game engine
    print("\n🎮 Creating Sample Game...")
    try:
        game = GameEngine()
        
        print(f"✓ Game created successfully!")
        print(f"✓ Players: {len(game.players)}")
        print(f"✓ Territories: {len(game.territories)}")
        
        # Show player information
        print("\n👥 Player Information:")
        for player in game.players:
            print(f"  • {player.name}: {len(player.territories)} territories, {player.reinforcements} reinforcements")
        
        # Show territory information
        print("\n🗺️ Territory Information:")
        for territory in game.territories[:5]:  # Show first 5 territories
            owner_name = "Unowned" if territory.owner < 0 else game.players[territory.owner].name
            print(f"  • {territory.name} ({territory.territory_type}): {owner_name}, {territory.troops} troops")
        
        if len(game.territories) > 5:
            print(f"  ... and {len(game.territories) - 5} more territories")
        
        # Show current game state
        print(f"\n🎯 Current Game State:")
        print(f"  • Phase: {PHASES[game.current_phase]}")
        print(f"  • Current Player: {game.get_current_player().name}")
        print(f"  • Game State: {game.game_state}")
        
        print("\n✅ Demo completed successfully!")
        print("\nTo play the full game, run: python main.py")
        
    except Exception as e:
        print(f"✗ Error creating game: {e}")
        print("This might be due to missing pygame dependency.")

def main():
    """Main demo function"""
    demo_game_structure()

if __name__ == "__main__":
    main()
