import sys
from PySide6 import QtCore, QtWidgets, QtGui
from pathlib import Path

def get_balls():

    path = Path.cwd() / r'SIDER\content\FDogg_BallServer'
    return [ball.stem for ball in path.iterdir() if ball.is_dir()]


def write_map(text, map, current_index, update_index, balls):

    new_text = text.replace(balls[current_index], balls[update_index], 1 )

    map.write_text(new_text)




class Buttons(QtWidgets.QPushButton):
    def __init__(self,parent):
        super().__init__()
        self.parent = parent
        self.prev_btn = QtWidgets.QPushButton("prev")
        self.next_btn = QtWidgets.QPushButton("next")

        self.seen = 1

        self.layout = QtWidgets.QHBoxLayout()
        self.layout.addWidget(self.prev_btn)
        self.layout.addWidget(self.next_btn)

        self.prev_btn.clicked.connect(lambda :self.get_ball('prev'))
        self.next_btn.clicked.connect(lambda :self.get_ball('next'))


    def get_ball(self, state):
        current_index = self.parent.balls.index(self.parent.selected_ball.text())

        if state == 'next':
            if current_index < len(self.parent.balls) - 1:
                text = self.parent.map.read_text()
                write_map(text,self.parent.map,current_index, current_index + 1, self.parent.balls)
                current_index += 1

                self.parent.selected_ball.setText(self.parent.balls[current_index])
                self.seen += 1
                self.parent.ball_label.setText(f'{self.seen}/{len(self.parent.balls)}')


        elif state == 'prev':
            if current_index > 0:
                text = self.parent.map.read_text()
                write_map(text, self.parent.map, current_index, current_index - 1, self.parent.balls)

                current_index -= 1

                self.parent.selected_ball.setText(self.parent.balls[current_index])
                self.seen -= 1
                self.parent.ball_label.setText(f'{self.seen}/{len(self.parent.balls)}')


class MyWidget(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('BallSelector')

        self.map =Path.cwd() / 'SIDER\content\FDogg_BallServer\map_competitions.txt'

        self.balls = get_balls()
        print(self.balls[0])
        self.buttons = Buttons(self)


        self.selected_ball = QtWidgets.QLabel(self.balls[0],
                                     alignment=QtCore.Qt.AlignCenter)

        self.ball_label = QtWidgets.QLabel(f'{self.buttons.seen}/{len(self.balls)}', alignment=QtCore.Qt.AlignTop)

        self.ball_font = self.selected_ball.font()
        self.ball_font.setPointSize(20)
        self.selected_ball.setFont(self.ball_font)

        self.layout = QtWidgets.QVBoxLayout(self)
        self.layout.addWidget(self.ball_label)
        self.layout.addWidget(self.selected_ball)
        self.layout.addLayout(self.buttons.layout)


if __name__ == "__main__":
    app = QtWidgets.QApplication([])

    widget = MyWidget()
    widget.resize(400, 100)
    widget.show()

    sys.exit(app.exec())