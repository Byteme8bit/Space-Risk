#!/usr/bin/env python3
"""
Simple launcher script for Space Risk Game
Checks dependencies and launches the game
"""

import sys
import subprocess
import importlib

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = ['pygame', 'numpy']
    missing_packages = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✓ {package} is installed")
        except ImportError:
            missing_packages.append(package)
            print(f"✗ {package} is missing")
    
    return missing_packages

def install_dependencies():
    """Install missing dependencies"""
    print("\nInstalling missing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("✗ Failed to install dependencies")
        return False

def main():
    """Main launcher function"""
    print("🚀 Space Risk - Expeditionary Force Edition")
    print("=" * 50)
    
    # Check dependencies
    missing = check_dependencies()
    
    if missing:
        print(f"\nMissing packages: {', '.join(missing)}")
        response = input("Would you like to install them now? (y/n): ")
        
        if response.lower() in ['y', 'yes']:
            if install_dependencies():
                print("\nDependencies installed! Launching game...")
            else:
                print("Please install dependencies manually and try again.")
                return
        else:
            print("Please install the required packages manually:")
            print("pip install -r requirements.txt")
            return
    
    # Launch the game
    print("\n🎮 Launching Space Risk...")
    try:
        import main
        main.main()
    except Exception as e:
        print(f"✗ Error launching game: {e}")
        print("Please check the error and try again.")

if __name__ == "__main__":
    main()
