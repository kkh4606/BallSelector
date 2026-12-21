import sys
from PySide6.QtWidgets import QMainWindow,QApplication,QLabel
from pathlib import Path
from ball_selector_ui import Ui_MainWindow
import json

def get_balls():
    path = Path(r'E:\GAMES\Famous Dogg Base Game\SIDER\content\FDogg_BallServer')

    return [ball.stem for ball in path.iterdir() if ball.is_dir()]



def write_map(text, map, current_index, update_index, balls):

    new_text = text.replace(balls[current_index], balls[update_index], 1 )

    map.write_text(new_text)


def get_settings(path):
    return json.loads(path.read_text())




class BallSelector(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle('BallSelector')


        self.map = Path(r'E:\GAMES\Famous Dogg Base Game\SIDER\content\FDogg_BallServer\map_competitions.txt')



        self.balls = get_balls()
        self.seen = 1


        # Settings

        self.save_path = Path.home() / 'documents'/ 'config' / 'data.json'

        self.settings = get_settings(self.save_path)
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
                self.save_path.write_text(content)

                self.ball_img.setText(self.balls[current_index])
                self.current_ball.setText(self.balls[current_index])
                self.seen += 1



        elif state == 'prev':
            if current_index > 0:
                text = self.map.read_text()
                write_map(text, self.map, current_index, current_index - 1, self.balls)

                current_index -= 1

                content = json.dumps({'current_ball': self.balls[current_index]})
                self.save_path.write_text(content)

                self.ball_img.setText(self.balls[current_index])
                self.current_ball.setText(self.balls[current_index])
                self.seen -= 1



if __name__ == "__main__":
    settings_dict = {
        'current_ball': 'Puma Stellar Nitro Ultimate EPL 26-27'
    }

    save_path = Path.home() /'documents' /'config'


    if not save_path.exists():
        save_path.mkdir(exist_ok=True)
        settings_str = json.dumps(settings_dict)
        data_path = save_path / 'data.json'
        data_path.write_text(settings_str)


    app = QApplication([])

    window = BallSelector()

    window.show()
    sys.exit(app.exec())