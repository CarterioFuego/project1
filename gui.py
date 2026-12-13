from PyQt6.QtGui import QIntValidator
from PyQt6.QtWidgets import (
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
from voting import VotingSystem

class VotingWindow(QMainWindow):
    def __init__(self, voting_system: VotingSystem) -> None:
        super().__init__()
        self._voting_system = voting_system

        self.setWindowTitle("Student Voting System")
        self.setFixedSize(400, 400)

        self.titleLabel = QLabel("Student Voting System")
        self.instructionLabel = QLabel("Enter candidate number (1-3):")

        self.candidateInput = QLineEdit()
        self.candidateInput.setPlaceholderText("Enter 1, 2, or 3")
        self.candidateInput.setValidator(QIntValidator(1, 3, self))

        self.voteButton = QPushButton("Submit Vote")
        self.messageLabel = QLabel("")

        self.phineasLabel = QLabel()
        self.baljeetLabel = QLabel()
        self.bufordLabel = QLabel()
        self.totalLabel = QLabel()

        self.refreshButton = QPushButton("Refresh Results")

        layout = QVBoxLayout()
        layout.addWidget(self.titleLabel)
        layout.addWidget(self.instructionLabel)
        layout.addWidget(self.candidateInput)
        layout.addWidget(self.voteButton)
        layout.addWidget(self.messageLabel)

        layout.addWidget(self.phineasLabel)
        layout.addWidget(self.baljeetLabel)
        layout.addWidget(self.bufordLabel)
        layout.addWidget(self.totalLabel)

        layout.addWidget(self.refreshButton)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        self.voteButton.clicked.connect(self.submit_vote)
        self.refreshButton.clicked.connect(self.refresh_results)

        self.refresh_results()

    def submit_vote(self) -> None:
        candidate_text = self.candidateInput.text().strip()
        if not candidate_text:
            self.messageLabel.setText("Please enter a candidate number.")
            return
        try:
            candidate_id = int(candidate_text)
            candidate = self._voting_system.cast_vote(candidate_id)
            self.messageLabel.setText(f"Vote submitted for {candidate}.")
            self.candidateInput.clear()
            self.refresh_results()
        except ValueError as error:
            self.messageLabel.setText(str(error))
        except Exception as error:
            QMessageBox.critical(self, "Error", str(error))
    def refresh_results(self) -> None:
        results = self._voting_system.get_results()
        self.phineasLabel.setText(f"Phineas: {results['Phineas']}")
        self.baljeetLabel.setText(f"Baljeet: {results['Baljeet']}")
        self.bufordLabel.setText(f"Buford: {results['Buford']}")
        self.totalLabel.setText(f"Total Votes: {self._voting_system.get_total()}")