#!/bin/bash

# Readout Run Script

# Activate virtual environment
if [ -d "venv" ]; then
    source venv/bin/activate
else
    echo "❌ Virtual environment not found. Please run ./setup.sh first"
    exit 1
fi

# Check for .env file
if [ ! -f ".env" ]; then
    echo "❌ .env file not found. Please create one with your ANTHROPIC_API_KEY"
    exit 1
fi

# Check if API key is set
if ! grep -q "ANTHROPIC_API_KEY=sk-" .env; then
    echo "⚠️  Warning: ANTHROPIC_API_KEY may not be set correctly in .env"
    echo "   Make sure you have a valid API key from https://console.anthropic.com/"
fi

# Run the application
echo "🚀 Starting Readout..."
echo "Press Cmd+Shift+R to summarize active content"
echo "Press Ctrl+C to quit"
echo ""

python3 readout.py
