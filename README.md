# Readout

A macOS application that provides instant TL;DR summaries of your current content with a simple keyboard shortcut.

## Features

- Global keyboard shortcut to trigger summarization
- Extracts content from active applications (browsers, documents, etc.)
- AI-powered accurate summaries using Claude API
- Non-obstructive floating window display

## Requirements

- macOS
- Python 3.8+
- Anthropic API key

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file with your Anthropic API key:

```
ANTHROPIC_API_KEY=your_api_key_here
```

## Usage

```bash
python readout.py
```

Default keyboard shortcut: `Cmd+Shift+R`

## How it works

1. Press the keyboard shortcut
2. The app captures content from your active window
3. Claude API generates a concise, accurate summary
4. Summary appears in a floating window at the top-right corner
