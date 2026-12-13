import sys
from PyQt6.QtWidgets import QApplication
from voting import VotingSystem
from gui import VotingWindow

def main() -> None:
    """Start the voting application."""
    app = QApplication(sys.argv)
    voting_system = VotingSystem()
    window = VotingWindow(voting_system)
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
