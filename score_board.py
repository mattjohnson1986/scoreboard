# This Python file uses the following encoding: utf-8

# if __name__ == "__main__":
#     pass

from team_select_ui import TeamSelect
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.QtCore import pyqtSlot
import sys
from hardware_interface import HardwareInterface


class ScoreBoard(QMainWindow):

    def __init__(self, parent=None):
        super(ScoreBoard, self).__init__(parent)

        self.main_window = None

        # init hardware interface
        self.hw = HardwareInterface()

        # start with team select ui
        self.run_team_select()

    def run_team_select(self):
        # start with team select ui
        self.main_window = TeamSelect()
        self.main_window.show()

        self.main_window.home_team_name.connect(self.set_home_team)
        self.main_window.away_team_name.connect(self.set_away_team)
        self.main_window.period_length.connect(self.set_period_length)
        self.main_window.start.connect(self.start_game)

    @pyqtSlot(str, str)
    def set_home_team(self, city, team):
        self.hw.set_home_team(city, team)

    @pyqtSlot(str, str)
    def set_away_team(self, city, team):
        self.hw.set_away_team(city, team)

    @pyqtSlot(int)
    def set_period_length(self, period_len):
        self.period_length = period_len
        self.set_time(period_len)

    @pyqtSlot()
    def start_game(self):
        pass

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = ScoreBoard()
    sys.exit(app.exec())



