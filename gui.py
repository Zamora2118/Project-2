from PyQt6 import QtCore, QtGui, QtWidgets


class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(430, 430)
        Form.setMaximumSize(QtCore.QSize(430, 430))

        self.labelTitle = QtWidgets.QLabel(parent=Form)
        self.labelTitle.setGeometry(QtCore.QRect(110, 15, 210, 30))
        self.labelTitle.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.labelTitle.setObjectName("labelTitle")

        self.labelName = QtWidgets.QLabel(parent=Form)
        self.labelName.setGeometry(QtCore.QRect(35, 60, 110, 25))
        self.labelName.setObjectName("labelName")

        self.inputName = QtWidgets.QLineEdit(parent=Form)
        self.inputName.setGeometry(QtCore.QRect(170, 60, 210, 25))
        self.inputName.setObjectName("inputName")

        self.labelAttempts = QtWidgets.QLabel(parent=Form)
        self.labelAttempts.setGeometry(QtCore.QRect(35, 95, 110, 25))
        self.labelAttempts.setObjectName("labelAttempts")

        self.inputAttempts = QtWidgets.QLineEdit(parent=Form)
        self.inputAttempts.setGeometry(QtCore.QRect(170, 95, 210, 25))
        self.inputAttempts.setObjectName("inputAttempts")

        self.labelScore1 = QtWidgets.QLabel(parent=Form)
        self.labelScore1.setGeometry(QtCore.QRect(35, 140, 110, 25))
        self.labelScore1.setObjectName("labelScore1")

        self.inputScore1 = QtWidgets.QLineEdit(parent=Form)
        self.inputScore1.setGeometry(QtCore.QRect(170, 140, 210, 25))
        self.inputScore1.setObjectName("inputScore1")

        self.labelScore2 = QtWidgets.QLabel(parent=Form)
        self.labelScore2.setGeometry(QtCore.QRect(35, 172, 110, 25))
        self.labelScore2.setObjectName("labelScore2")

        self.inputScore2 = QtWidgets.QLineEdit(parent=Form)
        self.inputScore2.setGeometry(QtCore.QRect(170, 172, 210, 25))
        self.inputScore2.setObjectName("inputScore2")

        self.labelScore3 = QtWidgets.QLabel(parent=Form)
        self.labelScore3.setGeometry(QtCore.QRect(35, 204, 110, 25))
        self.labelScore3.setObjectName("labelScore3")

        self.inputScore3 = QtWidgets.QLineEdit(parent=Form)
        self.inputScore3.setGeometry(QtCore.QRect(170, 204, 210, 25))
        self.inputScore3.setObjectName("inputScore3")

        self.labelScore4 = QtWidgets.QLabel(parent=Form)
        self.labelScore4.setGeometry(QtCore.QRect(35, 236, 110, 25))
        self.labelScore4.setObjectName("labelScore4")

        self.inputScore4 = QtWidgets.QLineEdit(parent=Form)
        self.inputScore4.setGeometry(QtCore.QRect(170, 236, 210, 25))
        self.inputScore4.setObjectName("inputScore4")

        self.pushButtonSubmit = QtWidgets.QPushButton(parent=Form)
        self.pushButtonSubmit.setGeometry(QtCore.QRect(90, 280, 250, 36))
        self.pushButtonSubmit.setObjectName("pushButtonSubmit")

        self.labelMessage = QtWidgets.QLabel(parent=Form)
        self.labelMessage.setGeometry(QtCore.QRect(70, 322, 290, 22))
        self.labelMessage.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.labelMessage.setObjectName("labelMessage")

        self.labelResults = QtWidgets.QLabel(parent=Form)
        self.labelResults.setGeometry(QtCore.QRect(35, 350, 120, 20))
        self.labelResults.setObjectName("labelResults")

        self.resultBox = QtWidgets.QTextEdit(parent=Form)
        self.resultBox.setGeometry(QtCore.QRect(35, 373, 345, 45))
        self.resultBox.setReadOnly(True)
        self.resultBox.setObjectName("resultBox")

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Student Grade Tracker"))
        self.labelTitle.setText(_translate("Form", "STUDENT GRADE TRACKER"))
        self.labelName.setText(_translate("Form", "Student Name:"))
        self.labelAttempts.setText(_translate("Form", "Attempts (1-4):"))
        self.labelScore1.setText(_translate("Form", "Score 1:"))
        self.labelScore2.setText(_translate("Form", "Score 2:"))
        self.labelScore3.setText(_translate("Form", "Score 3:"))
        self.labelScore4.setText(_translate("Form", "Score 4:"))
        self.pushButtonSubmit.setText(_translate("Form", "SUBMIT"))
        self.labelMessage.setText(_translate("Form", ""))
        self.labelResults.setText(_translate("Form", "Current Results"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Form = QtWidgets.QWidget()
    ui = Ui_Form()
    ui.setupUi(Form)
    Form.show()
    sys.exit(app.exec())
