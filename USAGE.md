# Readout Usage Guide

## Quick Start

### 1. Setup

```bash
./setup.sh
```

This will:
- Create a Python virtual environment
- Install all dependencies
- Create a `.env` file template

### 2. Configure API Key

Edit `.env` and add your Anthropic API key:

```
ANTHROPIC_API_KEY=sk-ant-xxxxx
```

Get your API key from [Anthropic Console](https://console.anthropic.com/)

### 3. Run

```bash
./run.sh
```

### 4. Grant Permissions

When running for the first time, macOS will ask for accessibility permissions:

1. Open **System Preferences** → **Security & Privacy** → **Privacy** → **Accessibility**
2. Add Terminal (or your terminal app) to the list
3. Enable the checkbox

## Using Readout

1. Navigate to any content (browser, document, text editor, etc.)
2. Press **Cmd+Shift+R**
3. A floating window will appear with the summary in the top-right corner
4. The window will auto-dismiss after 30 seconds, or click the ✕ to close it

## How It Works

1. **Content Extraction**: When you press the hotkey, Readout captures all visible content from your active window
2. **AI Summarization**: The content is sent to Claude API with strict instructions to be accurate and concise
3. **Non-Obstructive Display**: The summary appears in a small floating window that doesn't block your view

## Features

- **Accurate Summaries**: Uses Claude with temperature=0 and strict prompting to avoid hallucinations
- **Non-Obstructive**: Floating window in top-right corner, draggable and auto-dismissing
- **Fast**: Processes content and returns summary in seconds
- **Privacy-Conscious**: Content is only sent to Claude API when you trigger the hotkey

## Tips

- Works best with text-heavy content (articles, documents, code, etc.)
- If content is too long, only the first ~15,000 characters are summarized
- The window is draggable - click and hold to move it
- Auto-hides after 30 seconds to keep your screen clean

## Troubleshooting

### "No content found"
- Make sure you're on a window with text content
- Some applications may restrict content access

### "Error: ANTHROPIC_API_KEY not found"
- Check that `.env` file exists
- Ensure your API key is correctly formatted: `ANTHROPIC_API_KEY=sk-ant-...`

### Hotkey not working
- Verify accessibility permissions are granted
- Check if another app is using the same keyboard shortcut

### Want to change the hotkey?
Edit `readout.py` and modify the hotkey parameter in the `HotkeyListener` initialization:

```python
self.hotkey_listener = HotkeyListener(hotkey='<cmd>+<shift>+r')
```

Supported modifiers: `<cmd>`, `<shift>`, `<ctrl>`, `<alt>`

## System Requirements

- macOS 10.14+
- Python 3.8+
- Anthropic API key
- Accessibility permissions
