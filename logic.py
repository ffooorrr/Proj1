from PyQt6.QtWidgets import *
from gui import *
import csv


class Logic(QMainWindow, Ui_MainWindow):

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.voter_ids = []
        self.john_votes = 0
        self.jane_votes = 0

        self.create_file()

        self.submitButton.clicked.connect(self.submit)

    def create_file(self):
        """Creates voters.csv and loads existing voter IDs"""
        with open("voters.csv", "a", newline="") as file:
            writer = csv.writer(file)

            if file.tell() == 0:
                writer.writerow(["Voter ID", "Candidate"])

        with open("voters.csv", "r", newline="") as file:
            reader = csv.reader(file)
            next(reader)

            for row in reader:
                if row:
                    self.voter_ids.append(row[0])

                    if row[1] == "John":
                        self.john_votes += 1
                    elif row[1] == "Jane":
                        self.jane_votes += 1

    def submit(self):
        """Validates voter ID and records the vote"""
        voter_id = self.idInput.text().strip()

        if voter_id == "":
            self.show_message("Enter your ID.", "red")
            return

        if not voter_id.isalnum():
            self.show_message("ID must contain only letters and numbers.", "red")
            return

        if voter_id in self.voter_ids:
            self.show_message("Already Voted.", "red")
            return

        if self.JohnRadioButton.isChecked():
            candidate = "John"

        elif self.JaneRadioButton.isChecked():
            candidate = "Jane"

        else:
            self.show_message("Please select a candidate.", "red")
            return

        if candidate == "John":
            self.john_votes += 1
        else:
            self.jane_votes += 1

        self.voter_ids.append(voter_id)

        with open("voters.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([voter_id, candidate])

        total_votes = self.john_votes + self.jane_votes

        self.show_message(
            f"Vote recorded! John: {self.john_votes}, "
            f"Jane: {self.jane_votes}, Total: {total_votes}",
            "green"
        )

        self.idInput.clear()
        self.JohnRadioButton.setChecked(False)
        self.JaneRadioButton.setChecked(False)

    def show_message(self, message, color):
        """Displays a status message with a color"""
        self.statusLabel.setText(message)
        self.statusLabel.setStyleSheet(f"color: {color};")
