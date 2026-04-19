from PyQt5.QtCore import Qt, QTimer, QTime
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QLineEdit,
)

from instr import *
from final_win import *


class Experiment:
    def __init__(self, age, test1, test2, test3):
        self.age = age
        self.t1 = test1
        self.t2 = test2
        self.t3 = test3


class TestWin(QWidget):
    def __init__(self):
        """The window in which the survey is conducted."""
        super().__init__()

        self.initUI()
        self.connects()
        self.set_appear()

        self.show()

    def set_appear(self):
        """Set window appearance."""
        self.setWindowTitle(txt_title)
        self.resize(win_width, win_height)
        self.move(win_x, win_y)

    def initUI(self):
        """Create UI elements."""
        self.btn_next = QPushButton(txt_sendresults)
        self.btn_test1 = QPushButton(txt_starttest1)
        self.btn_test2 = QPushButton(txt_starttest2)
        self.btn_test3 = QPushButton(txt_starttest3)

        self.text_name = QLabel(txt_name)
        self.text_age = QLabel(txt_age)
        self.text_test1 = QLabel(txt_test1)
        self.text_test2 = QLabel(txt_test2)
        self.text_test3 = QLabel(txt_test3)

        self.text_timer = QLabel(txt_timer)
        self.text_timer.setFont(QFont("Times", 36, QFont.Bold))

        self.line_name = QLineEdit(txt_hintname)
        self.line_age = QLineEdit(txt_hintage)
        self.line_test1 = QLineEdit(txt_hinttest1)
        self.line_test2 = QLineEdit(txt_hinttest2)
        self.line_test3 = QLineEdit(txt_hinttest3)

        # Layouts
        self.l_line = QVBoxLayout()
        self.r_line = QVBoxLayout()
        self.h_line = QHBoxLayout()

        # Right side (timer)
        self.r_line.addWidget(self.text_timer, alignment=Qt.AlignCenter)

        # Left side (inputs)
        self.l_line.addWidget(self.text_name)
        self.l_line.addWidget(self.line_name)

        self.l_line.addWidget(self.text_age)
        self.l_line.addWidget(self.line_age)

        self.l_line.addWidget(self.text_test1)
        self.l_line.addWidget(self.btn_test1)
        self.l_line.addWidget(self.line_test1)

        self.l_line.addWidget(self.text_test2)
        self.l_line.addWidget(self.btn_test2)
        self.l_line.addWidget(self.line_test2)

        self.l_line.addWidget(self.text_test3)
        self.l_line.addWidget(self.btn_test3)
        self.l_line.addWidget(self.line_test3)

        self.l_line.addWidget(self.btn_next, alignment=Qt.AlignCenter)

        self.h_line.addLayout(self.l_line)
        self.h_line.addLayout(self.r_line)

        self.setLayout(self.h_line)

    def next_click(self):
        """Go to final window."""
        self.hide()
        self.exp = Experiment(
            int(self.line_age.text()),
            self.line_test1.text(),
            self.line_test2.text(),
            self.line_test3.text(),
        )
        self.fw = FinalWin(self.exp)

    # ---------------- TIMER FUNCTIONS ----------------

    def timer_test(self):
        self.time = QTime(0, 0, 15)
        self.timer = QTimer()
        self.timer.timeout.connect(self.timer1Event)
        self.timer.start(1000)

    def timer_sits(self):
        self.time = QTime(0, 0, 30)
        self.timer = QTimer()
        self.timer.timeout.connect(self.timer2Event)
        self.timer.start(1500)

    def timer_final(self):
        self.time = QTime(0, 1, 0)
        self.timer = QTimer()
        self.timer.timeout.connect(self.timer3Event)
        self.timer.start(1000)

    def timer1Event(self):
        self.time = self.time.addSecs(-1)
        self.text_timer.setText(self.time.toString("hh:mm:ss"))

        if self.time.toString("hh:mm:ss") == "00:00:00":
            self.timer.stop()

    def timer2Event(self):
        self.time = self.time.addSecs(-1)
        self.text_timer.setText(self.time.toString("hh:mm:ss")[6:8])

        if self.time.toString("hh:mm:ss") == "00:00:00":
            self.timer.stop()

    def timer3Event(self):
        self.time = self.time.addSecs(-1)
        self.text_timer.setText(self.time.toString("hh:mm:ss"))

        seconds = int(self.time.toString("hh:mm:ss")[6:8])

        if seconds >= 45 or seconds <= 15:
            self.text_timer.setStyleSheet("color: rgb(0,255,0)")
        else:
            self.text_timer.setStyleSheet("color: rgb(0,0,0)")

        if self.time.toString("hh:mm:ss") == "00:00:00":
            self.timer.stop()

    # ---------------- CONNECTIONS ----------------

    def connects(self):
        self.btn_next.clicked.connect(self.next_click)
        self.btn_test1.clicked.connect(self.timer_test)
        self.btn_test2.clicked.connect(self.timer_sits)
        self.btn_test3.clicked.connect(self.timer_final)