# Space Risk - Expeditionary Force Edition

A space-themed Risk game inspired by Craig Alanson's popular Expeditionary Force series! Command your faction across the galaxy, from Earth to Paradise, and beyond the Gateway.

## 🚀 Game Overview

Space Risk combines the classic Risk board game mechanics with the rich universe of the Expeditionary Force series. Players take control of one of four factions:

- **Human/UNEF** (Blue) - The underdogs from Earth
- **Kristang** (Red) - Aggressive reptilian warriors
- **Ruhar** (Green) - Advanced technological species
- **Maxolhx** (Purple) - Ancient and powerful civilization

## 🎮 Game Features

### Territories
The game features 20 unique territories based on locations from the Expeditionary Force series:

- **Earth System**: Earth, Luna Base, Mars Colony, Orbital Station
- **Paradise System**: Paradise, Paradise Moon, Paradise Station, Paradise Gateway
- **Kristang Space**: Kristang Homeworld, Kristang Outpost, Kristang Shipyard
- **Ruhar Space**: Ruhar Homeworld, Ruhar Research, Ruhar Military
- **Maxolhx Space**: Maxolhx Core, Maxolhx Fleet, Maxolhx Command
- **Special Locations**: Flying Dutchman, Gateway, ExForce Base

### Gameplay Mechanics

1. **Reinforcement Phase**: Add troops to your territories
2. **Attack Phase**: Conquer enemy territories through dice-based combat
3. **Fortification Phase**: Move troops between your territories

### Special Features

- **Space-themed graphics** with cosmic colors and effects
- **Strategic territory connections** representing space lanes
- **Dice-based combat system** with visual feedback
- **Player elimination** mechanics
- **Victory conditions** based on total territory control

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7 or higher
- Pygame 2.5.2
- NumPy 1.24.3

### Installation Steps

1. **Clone or download** the game files
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the game**:
   ```bash
   python main.py
   ```

## 🎯 How to Play

### Controls
- **Mouse**: Click territories to select, attack, or reinforce
- **Spacebar**: Advance to next game phase
- **R**: Reset the game
- **Escape**: Quit the game

### Game Rules

1. **Starting**: Each player begins with 20 troops distributed across their territories
2. **Reinforcements**: Gain troops based on territory count (minimum 3 per turn)
3. **Combat**: Roll dice to determine battle outcomes
   - Attacker rolls up to 3 dice
   - Defender rolls up to 2 dice
   - Highest dice win, ties go to defender
4. **Victory**: Eliminate all other players by conquering their territories

### Strategy Tips

- **Control key territories** like the Flying Dutchman for strategic mobility
- **Build up forces** before launching major offensives
- **Use fortification** to consolidate your position
- **Watch for elimination** opportunities when players are weak

## 🎨 Technical Details

### Architecture
- **Main Game Loop**: `main.py` - Handles pygame initialization and main loop
- **Game Engine**: `game_engine.py` - Core game logic and state management
- **UI Manager**: `ui_manager.py` - User interface and rendering
- **Territory System**: `territory.py` - Individual territory management
- **Player System**: `player.py` - Player state and resources
- **Constants**: `constants.py` - Game configuration and settings

### Graphics
- **Resolution**: 1200x800 pixels
- **Frame Rate**: 60 FPS
- **Color Scheme**: Space-themed with cosmic blues, greens, and purples
- **UI Elements**: Modern button design with hover effects

## 🌟 Expeditionary Force References

This game incorporates elements from Craig Alanson's Expeditionary Force series:

- **Locations**: Real places from the books like Paradise, the Gateway, and various alien homeworlds
- **Factions**: The four main species from the series
- **Special Units**: References to the Flying Dutchman starship and ExForce troops
- **Themes**: Space exploration, alien contact, and strategic warfare

## 🔧 Customization

### Adding New Territories
Edit the `create_territories()` method in `game_engine.py` to add new locations.

### Modifying Factions
Update the `create_players()` method to change faction names, colors, or add new players.

### Adjusting Game Balance
Modify constants in `constants.py` to change:
- Starting troop counts
- Reinforcement rates
- Victory conditions

## 🐛 Troubleshooting

### Common Issues

1. **Pygame not found**: Ensure pygame is installed with `pip install pygame`
2. **Display issues**: Check your screen resolution supports 1200x800
3. **Performance problems**: Close other applications to free up system resources

### System Requirements
- **OS**: Windows 10/11, macOS 10.14+, or Linux
- **RAM**: 4GB minimum, 8GB recommended
- **Graphics**: Any modern graphics card with OpenGL support

## 📚 Future Enhancements

Potential features for future versions:
- **AI opponents** with different difficulty levels
- **Campaign mode** with story-driven scenarios
- **Multiplayer support** for online play
- **Sound effects** and background music
- **Save/load game** functionality
- **Achievement system** for completing objectives

## 🤝 Contributing

Feel free to contribute to this project by:
- Reporting bugs
- Suggesting new features
- Improving the code
- Adding new territories or factions

## 📄 License

This project is created for educational and entertainment purposes. The Expeditionary Force series is the property of Craig Alanson.

---

**Enjoy conquering the galaxy in Space Risk - Expeditionary Force Edition!** 🚀✨

*"The galaxy is a dangerous place, but fortune favors the bold!"* - Skippy the Magnificent
