#!/bin/bash

# Readout Setup Script for macOS

echo "🚀 Setting up Readout..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Check for .env file
if [ ! -f ".env" ]; then
    echo "⚙️  Creating .env file..."
    cp .env.example .env
    echo ""
    echo "⚠️  IMPORTANT: Please edit .env and add your Anthropic API key"
    echo "   Get your API key from: https://console.anthropic.com/"
    echo ""
else
    echo "✅ .env file already exists"
fi

# Request accessibility permissions
echo ""
echo "🔐 IMPORTANT: macOS Accessibility Permissions Required"
echo ""
echo "Readout needs accessibility permissions to:"
echo "  • Listen for global keyboard shortcuts"
echo "  • Extract content from active applications"
echo ""
echo "When you run Readout for the first time, macOS will prompt you to grant"
echo "accessibility permissions. Please allow this in:"
echo "  System Preferences → Security & Privacy → Privacy → Accessibility"
echo ""

# Make readout.py executable
chmod +x readout.py

echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "  1. Edit .env and add your ANTHROPIC_API_KEY"
echo "  2. Run: ./run.sh"
echo "  3. Grant accessibility permissions when prompted"
echo "  4. Press Cmd+Shift+R to summarize any content!"
