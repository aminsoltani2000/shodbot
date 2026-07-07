
import subprocess

class Notification:
    """Show a desktop notification in Linux using notify-send"""

    @staticmethod
    def chat_notify(self, title, message):
        try:
            subprocess.run(['notify-send', title, message])
            return True
        except FileNotFoundError:
            print("notify-send not found. Try installing libnotify-bin")
            return False


