import sys
from PySide6.QtWidgets import QMainWindow,QApplication,QLabel
from pathlib import Path
from ball_selector_ui import Ui_MainWindow
import json

def get_balls():
    path = Path.cwd() / r'\SIDER\content\FDogg_BallServer'

    if not path.exists():
        return ['FDogg_BallServer not found.Be sure you place the files in the same directory.']

    return [ball.stem for ball in path.iterdir() if ball.is_dir()]



def write_map(text, map, current_index, update_index, balls):

    new_text = text.replace(balls[current_index], balls[update_index], 1 )

    map.write_text(new_text)


def settings(path):
    return json.loads(path.read_text())




class BallSelector(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle('BallSelector')

        self.map = Path.cwd() / r'SIDER\content\FDogg_BallServer\map_competitions.txt'





        self.balls = get_balls()
        self.seen = 1


        # Settings
        self.setting_path = Path.cwd() / 'save/settings.json'
        self.settings = settings(self.setting_path)
        self.current_selected_ball = self.settings.get('current_ball')



        # label display texts
        self.ball_img.setText(self.current_selected_ball)


        self.current_ball.setText(self.current_selected_ball)

        # Buttons signals
        self.prev_btn.clicked.connect(lambda :self.get_ball('prev'))
        self.next_btn.clicked.connect(lambda :self.get_ball('next'))

    def get_ball(self, state):
        current_index = self.balls.index(self.current_ball.text())

        if state == 'next':
            if current_index < len(self.balls) - 1:
                text = self.map.read_text()
                write_map(text,self.map,current_index, current_index + 1, self.balls)



                current_index += 1

                content = json.dumps({'current_ball': self.balls[current_index]})
                self.setting_path.write_text(content)

                self.ball_img.setText(self.balls[current_index])
                self.current_ball.setText(self.balls[current_index])
                self.seen += 1
                # self.ball_label.setText(f'{self.seen}/{len(self.balls)}')


        elif state == 'prev':
            if current_index > 0:
                text = self.map.read_text()
                write_map(text, self.map, current_index, current_index - 1, self.balls)

                current_index -= 1

                content = json.dumps({'current_ball': self.balls[current_index]})
                self.setting_path.write_text(content)

                self.ball_img.setText(self.balls[current_index])
                self.current_ball.setText(self.balls[current_index])
                self.seen -= 1
                # self.ball_label.setText(f'{self.seen}/{len(self.balls)}')


if __name__ == "__main__":
    app = QApplication([])

    window = BallSelector()

    window.show()
    sys.exit(app.exec())