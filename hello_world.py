import sys
from PySide6 import QtCore, QtWidgets, QtGui
from pathlib import Path

def get_balls():
    path = Path(r'E:\GAMES\Famous Dogg Base Game\SIDER\content\FDogg_BallServer')
    return [ball.stem for ball in path.iterdir() if ball.is_dir()]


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



        self.prev_btn.clicked.connect(self.get_prev_ball)
        self.next_btn.clicked.connect(self.get_next_ball)




    def get_next_ball(self):

        current_index = self.parent.balls.index(self.parent.selected_ball.text())
        if current_index < len(self.parent.balls) - 1:
            text = self.parent.map.read_text()
            new_text = text.replace(self.parent.balls[current_index], self.parent.balls[current_index +1], 1)

            self.parent.map.write_text(new_text)

            current_index += 1


            self.parent.selected_ball.setText(self.parent.balls[current_index])
            self.seen += 1
            self.parent.ball_label.setText(f'{self.seen}/{len(self.parent.balls)}')







    def get_prev_ball(self):

        current_index = self.parent.balls.index(self.parent.selected_ball.text())
        if current_index > 0:
            text = self.parent.map.read_text()
            new_text = text.replace(self.parent.balls[current_index], self.parent.balls[current_index - 1], 1)

            self.parent.map.write_text(new_text)

            current_index -= 1

            self.parent.selected_ball.setText(self.parent.balls[current_index])

            self.seen -= 1
            self.parent.ball_label.setText(f'{self.seen}/{len(self.parent.balls)}')









class MyWidget(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.map = Path(r'E:\GAMES\Famous Dogg Base Game\SIDER\content\FDogg_BallServer\map_competitions.txt')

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
    widget.resize(800, 600)
    widget.show()

    sys.exit(app.exec())