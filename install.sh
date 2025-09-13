#!/bin/bash

# FastMCP Hello Server Installation Script
# This script sets up the FastMCP 2.0 Hello Server

set -e  # Exit on any error

echo "🚀 FastMCP 2.0 Hello Server Setup"
echo "=================================="

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    echo "Please install Python 3.8+ and try again."
    exit 1
fi

PYTHON_VERSION=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
echo "✅ Found Python $PYTHON_VERSION"

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv .venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📚 Installing FastMCP 2.0 and dependencies..."
pip install -r requirements.txt

echo ""
echo "🎉 Installation completed successfully!"
echo ""
echo "To run the server:"
echo "  1. Activate the virtual environment: source .venv/bin/activate"
echo "  2. Run the server: python server.py"
echo "  3. Run tests: python test_server.py"
echo ""
echo "For Claude Desktop integration, use the configuration in claude-config.json"
echo ""
echo "📖 Documentation: https://gofastmcp.com"
