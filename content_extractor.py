"""
Content extraction from active applications on macOS
"""

import time
import pyperclip
from Quartz import (
    CGWindowListCopyWindowInfo,
    kCGWindowListOptionOnScreenOnly,
    kCGNullWindowID
)
from AppKit import NSWorkspace, NSPasteboard, NSPasteboardTypeString
from pynput.keyboard import Controller, Key


class ContentExtractor:
    """Extracts content from the currently active application"""

    def __init__(self):
        self.keyboard = Controller()

    def get_active_app_name(self):
        """Get the name of the currently active application"""
        workspace = NSWorkspace.sharedWorkspace()
        active_app = workspace.frontmostApplication()
        return active_app.localizedName() if active_app else None

    def get_active_content(self):
        """
        Extract content from the active application.
        Uses clipboard method: temporarily saves current clipboard,
        selects all and copies, extracts content, then restores clipboard.
        """
        try:
            # Save current clipboard content
            original_clipboard = pyperclip.paste()

            # Small delay to ensure the application is ready
            time.sleep(0.1)

            # Select all content (Cmd+A)
            with self.keyboard.pressed(Key.cmd):
                self.keyboard.press('a')
                self.keyboard.release('a')

            time.sleep(0.1)

            # Copy to clipboard (Cmd+C)
            with self.keyboard.pressed(Key.cmd):
                self.keyboard.press('c')
                self.keyboard.release('c')

            # Wait for clipboard to update
            time.sleep(0.2)

            # Get the copied content
            content = pyperclip.paste()

            # Restore original clipboard
            pyperclip.copy(original_clipboard)

            # Deselect (press Escape or click elsewhere)
            self.keyboard.press(Key.esc)
            self.keyboard.release(Key.esc)

            return content

        except Exception as e:
            print(f"Error extracting content: {e}")
            return None

    def get_selected_text(self):
        """
        Get currently selected text without affecting the selection.
        Alternative method that only gets selected text.
        """
        try:
            # Save current clipboard
            original_clipboard = pyperclip.paste()

            # Copy selection (Cmd+C)
            with self.keyboard.pressed(Key.cmd):
                self.keyboard.press('c')
                self.keyboard.release('c')

            time.sleep(0.1)

            # Get copied content
            content = pyperclip.paste()

            # Restore clipboard
            pyperclip.copy(original_clipboard)

            return content

        except Exception as e:
            print(f"Error getting selected text: {e}")
            return None
