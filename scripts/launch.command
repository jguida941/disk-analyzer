#!/bin/bash
# Disk Analyzer Launcher Script for macOS
# Creates a virtual environment, installs dependencies, and launches the GUI

set -e

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
VENV_DIR="$PROJECT_DIR/.venv"

echo "Disk Analyzer"
echo "================="

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed."
    echo "Please install Python 3 from https://www.python.org/downloads/"
    read -p "Press Enter to exit..."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment..."
    python3 -m venv "$VENV_DIR"
fi

# Activate virtual environment
source "$VENV_DIR/bin/activate"

# Install PyQt6 if not installed in venv
if ! python -c "import PyQt6" &> /dev/null; then
    echo "Installing PyQt6..."
    pip install --upgrade pip
    pip install PyQt6
    echo "PyQt6 installed successfully."
else
    echo "PyQt6 is already installed."
fi

# Launch the GUI
echo "Launching Disk Analyzer..."
cd "$PROJECT_DIR/src"
python gui.py
