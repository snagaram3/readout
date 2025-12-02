#!/usr/bin/env python3
"""
Readout - Instant TL;DR summaries with a keyboard shortcut
"""

import sys
import os
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QThread, pyqtSignal
from pynput import keyboard
from dotenv import load_dotenv

from content_extractor import ContentExtractor
from summarizer import Summarizer
from ui import FloatingWindow


class HotkeyListener(QThread):
    """Thread to listen for global keyboard shortcuts"""

    triggered = pyqtSignal()

    def __init__(self, hotkey='<cmd>+<shift>+r'):
        super().__init__()
        self.hotkey = hotkey
        self.running = True

    def run(self):
        """Start listening for hotkey"""
        with keyboard.GlobalHotKeys({
            self.hotkey: self.on_activate
        }) as listener:
            listener.join()

    def on_activate(self):
        """Called when hotkey is pressed"""
        if self.running:
            self.triggered.emit()

    def stop(self):
        """Stop listening"""
        self.running = False


class ReadoutApp:
    """Main application class"""

    def __init__(self):
        # Load environment variables
        load_dotenv()

        # Check for API key
        api_key = os.getenv('ANTHROPIC_API_KEY')
        if not api_key:
            print("Error: ANTHROPIC_API_KEY not found in .env file")
            print("Please create a .env file with your Anthropic API key")
            sys.exit(1)

        # Initialize components
        self.app = QApplication(sys.argv)
        self.window = FloatingWindow()
        self.extractor = ContentExtractor()
        self.summarizer = Summarizer(api_key)

        # Set up hotkey listener
        self.hotkey_listener = HotkeyListener()
        self.hotkey_listener.triggered.connect(self.on_hotkey_triggered)
        self.hotkey_listener.start()

        print("Readout is running...")
        print("Press Cmd+Shift+R to summarize active content")
        print("Press Ctrl+C to quit")

    def on_hotkey_triggered(self):
        """Handle hotkey activation"""
        try:
            # Extract content from active window
            self.window.show_loading()
            content = self.extractor.get_active_content()

            if not content or len(content.strip()) < 10:
                self.window.show_error("No content found to summarize")
                return

            # Generate summary
            summary = self.summarizer.summarize(content)

            # Display in floating window
            self.window.show_summary(summary)

        except Exception as e:
            self.window.show_error(f"Error: {str(e)}")

    def run(self):
        """Start the application"""
        return self.app.exec()

    def cleanup(self):
        """Cleanup resources"""
        self.hotkey_listener.stop()


def main():
    """Main entry point"""
    app = ReadoutApp()

    try:
        sys.exit(app.run())
    except KeyboardInterrupt:
        print("\nShutting down...")
        app.cleanup()
        sys.exit(0)


if __name__ == '__main__':
    main()
