from PyQt6.QtWidgets import QWidget
from gui import Ui_Form
from grade_logic import calculate_relative_grades, write_to_csv, format_results

class Logic(QWidget):
    """
    This class handles the grade calculator window
    """

    def __init__(self) -> None:
        """
        Sets up the GUI and connects the button.
        """
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.students: list[dict] = []

        self.ui.pushButtonSubmit.clicked.connect(self.submit_student)
        self.ui.inputAttempts.textChanged.connect(self.update_score_boxes)

        self.update_score_boxes()

    def update_score_boxes(self) -> None:
        """
        Shows only the score boxes needed for the attempts entered.
        """
        try:
            attempts = int(self.ui.inputAttempts.text().strip())
        except ValueError:
            attempts = 1

        if attempts < 1:
            attempts = 1
        elif attempts > 4:
            attempts = 4

        score_labels = [
            self.ui.labelScore1,
            self.ui.labelScore2,
            self.ui.labelScore3,
            self.ui.labelScore4
        ]

        score_inputs = [
            self.ui.inputScore1,
            self.ui.inputScore2,
            self.ui.inputScore3,
            self.ui.inputScore4
        ]

        for i in range(4):
            visible = i < attempts
            score_labels[i].setVisible(visible)
            score_inputs[i].setVisible(visible)

    def submit_student(self) -> None:
        """
        Checks the input and calculates grades and updates the results
        """
        try:
            name = self.ui.inputName.text().strip()
            if name == "":
                raise ValueError("Enter student name")

            attempts_text = self.ui.inputAttempts.text().strip()
            if attempts_text == "":
                raise ValueError("Enter attempts")

            attempts = int(attempts_text)
            if attempts < 1 or attempts > 4:
                raise ValueError("Attempts must be 1 to 4")

            score_inputs = [
                self.ui.inputScore1,
                self.ui.inputScore2,
                self.ui.inputScore3,
                self.ui.inputScore4
            ]

            scores: list[int] = []

            for i in range(attempts):
                score_text = score_inputs[i].text().strip() #looked up how to complete this

                if score_text == "":
                    raise ValueError(f"Enter score {i + 1}")

                score = int(score_text)

                if score < 0 or score > 100:
                    raise ValueError("Scores must be 0 to 100")

                scores.append(score)

            final_score = max(scores)

            self.students.append({
                "name": name,
                "scores": scores,
                "final": final_score,
                "grade": ""
            })

            self.students = calculate_relative_grades(self.students)
            write_to_csv(self.students)
            self.show_results()

            self.ui.labelMessage.setText("Student Submitted")
            self.ui.labelMessage.setStyleSheet("color: green;")

            self.clear_inputs()

        except ValueError as error:
            self.ui.labelMessage.setText(str(error))
            self.ui.labelMessage.setStyleSheet("color: red;")

    def show_results(self) -> None:
        """
        Displays the current results in the text box.
        """
        self.ui.resultBox.setPlainText(format_results(self.students))

    def clear_inputs(self) -> None:
        """
        Clears the input boxes after submitting
        """
        self.ui.inputName.clear()
        self.ui.inputAttempts.clear()
        self.ui.inputScore1.clear()
        self.ui.inputScore2.clear()
        self.ui.inputScore3.clear()
        self.ui.inputScore4.clear()
        self.update_score_boxes()