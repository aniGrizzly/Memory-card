from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QHBoxLayout, QVBoxLayout, QGroupBox, QRadioButton, QButtonGroup,
                             QPushButton, QLabel)
from random import shuffle


class Question():
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3


app = QApplication([])

radioGroup = QGroupBox("Варианты ответов")

rbtn_1 = QRadioButton("1.")
rbtn_2 = QRadioButton("2.")
rbtn_3 = QRadioButton("3.")
rbtn_4 = QRadioButton("4.")

buttons = QButtonGroup()
buttons.addButton(rbtn_1)
buttons.addButton(rbtn_2)
buttons.addButton(rbtn_3)
buttons.addButton(rbtn_4)

buttons_list = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]

v_line1 = QVBoxLayout()
h_line1 = QHBoxLayout()
h_line2 = QHBoxLayout()

h_line1.addWidget(rbtn_1)
h_line1.addWidget(rbtn_2)

h_line2.addWidget(rbtn_3)
h_line2.addWidget(rbtn_4)

v_line1.addLayout(h_line1)
v_line1.addLayout(h_line2)

radioGroup.setLayout(v_line1)

ansGroup = QGroupBox('Результат теста')

label_1 = QLabel('Правильно/неправильно')
label_2 = QLabel('"Правильный ответ"')

v_line2 = QVBoxLayout()

v_line2.addWidget(label_1)
v_line2.addWidget(label_2)

ansGroup.setLayout(v_line2)

btn_OK = QPushButton("Ответить")
label_question = QLabel("Когда родился Пушкин?")

layout_question = QHBoxLayout()
layout_radioGroups = QHBoxLayout()
layout_ans_btn = QHBoxLayout()

layout_question.addWidget(label_question, alignment=Qt.AlignCenter)
layout_radioGroups.addWidget(radioGroup)
layout_radioGroups.addWidget(ansGroup)
layout_ans_btn.addWidget(btn_OK, stretch=2)

ansGroup.hide()


def show_result():
    radioGroup.hide()
    ansGroup.show()
    btn_OK.setText('Следующий вопрос?')


def show_question():
    buttons.setExclusive(False)
    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)
    buttons.setExclusive(True)
    radioGroup.show()
    ansGroup.hide()
    btn_OK.setText('Ответить')


def ask(q: Question):
    shuffle(buttons_list)
    buttons_list[0].setText(q.right_answer)
    buttons_list[1].setText(q.wrong1)
    buttons_list[2].setText(q.wrong2)
    buttons_list[3].setText(q.wrong3)
    label_question.setText(q.question)
    label_2.setText(q.right_answer)
    show_question()


question_list = []
question_list.append(Question('Когда родился Пушкин?', '1799', '1801', '1805', '1789'))
question_list.append(Question('Сколько стоит дробаш?', '17990', '18010', '18050', '17890'))
question_list.append(Question('Нет денег что делать?', 'работать', 'молиться', 'креститься', 'идти на ЗАВОД'))
question_list.append(Question('Сколько мне лет?', '15', '6', '17', '8'))


def show_correct(rest):
    label_1.setText(rest)
    show_result()


def check_answer():
    if buttons_list[0].isChecked():
        show_correct('Правильно')
    else:
        if buttons_list[1].isChecked() or buttons_list[2].isChecked() or buttons_list[3].isChecked():
            show_correct('Неправильно')


def next_question():
    window.cur_question += 1
    if window.cur_question >= len(question_list):
        window.cur_question = 0
    qwerty = question_list[window.cur_question]
    ask(qwerty)


def click_ok():
    if btn_OK.text() == "Ответить":
        check_answer()
    else:
        next_question()


btn_OK.clicked.connect(click_ok)

main_layout = QVBoxLayout()
main_layout.addLayout(layout_question, stretch=2)
main_layout.addLayout(layout_radioGroups, stretch=8)
main_layout.addStretch(1)
main_layout.addLayout(layout_ans_btn, stretch=1)
main_layout.addStretch(1)

window = QWidget()
window.setLayout(main_layout)
window.cur_question = -1
next_question()

window.setWindowTitle("Memory Card")
window.resize(600, 400)

window.show()
app.exec_()
