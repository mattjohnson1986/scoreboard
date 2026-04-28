# This Python file uses the following encoding: utf-8
import sys
import os

from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMainWindow, QGraphicsScene, QGraphicsPixmapItem
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import pyqtSlot, pyqtSignal, Qt, QRectF, QPropertyAnimation, QPointF, QEasingCurve, QObject, pyqtProperty

CURR_DIR = os.path.normpath(os.path.dirname(os.path.realpath(__file__)))

# Important:
# You need to run the following command to generate the ui_form.py file
#     pyside6-uic form.ui -o ui_form.py, or
#     pyside2-uic form.ui -o ui_form.py

FORM_CLASS, _ = uic.loadUiType(os.path.join(os.path.dirname(__file__), 'team_select.ui'))

team_mapping = {
    'NHL': {
        'Eastern': {
            'Atlantic': {
                'Toronto': 'Maple Leafs',
                'Montreal': 'Canadians',
                'Detroit': 'Red Wings',
                'Boston': 'Bruins',
                'Ottawa': 'Senators',
                'Buffalo': 'Sabres',
                'Florida': 'Panthers',
                'Tampa Bay': 'Lightning'
            },
            'Metropolitan': {
                'Carolina': 'Hurricains',
                'Pittsburgh': 'Penguins',
                'New_York': 'Islanders',
                'New York': 'Rangers',
                'Columbus': 'Blue Jackets',
                'Washington': 'Capitals',
                'Philadelphia': 'Flyers',
                'New Jersey': 'Devils'
            }
        },
        'Western': {
            'Central': {
                'Winnipeg': 'Jets',
                'Colorado': 'Avalanche',
                'Minnesota': 'Wild',
                'Dallas': 'Stars',
                'Utah': 'Mammoth',
                'Nashville': 'Predators',
                'Chicago': 'Blackhawks',
                'St. Louis': 'Blues'
            },
            'Pacific': {
                'Vancouver': 'Canucks',
                'Edmonton': 'Oilers',
                'Calgary': 'Flames',
                'Vegas': 'Golden Knights',
                'Seattle': 'Kraken',
                'Anaheim': 'Ducks',
                'Los Angeles': 'Kings',
                'San Jose': 'Sharks'
            }
        }
    },
    'AHL': {
        'Eastern': {
            'Atlantic': {
                'Providence': 'Bruins',
                'Scranton': 'Penguins',
                'Charlotte': 'Checkers',
                'Hershey': 'Bears',
                'Lehigh Valley': 'Phantoms',
                'Bridgeport': 'Islanders',
                'Springfield': 'Thunderbirds',
                'Hartford': 'Wolf Pack'
            },
            'North': {
                'Laval': 'Rockets',
                'Syracuse': 'Crunch',
                'Cleveland': 'Monsters',
                'Rochester': 'Americans',
                'Toronto': 'Marlies',
                'Belleville': 'Senators',
                'Utica': 'Comets'
            }
        },
        'Western': {
            'Pacific': {
                'Ontario': 'Reign',
                'Colorado': 'Eagles',
                'Bakersfield': 'Condors',
                'San Jose': 'Barracuda',
                'Coachella Valley': 'Firebirds',
                'San Diego': 'Gulls',
                'Tucson': 'Roadrunners',
                'Henderson': 'Silver Knights',
                'Calgary': 'Wranglers',
                'Abbotsford': 'Canucks'
            },
            'Central': {
                'Grand Rapids': 'Griffins',
                'Chicago': 'Wolve1s',
                'Texas': 'Stars',
                'Manitoba': 'Moose',
                'Milwaukee': 'Admirals',
                'Rockford': 'IceHogs',
                'Iowa': 'Wild'
            }
        }
    },
    'CHL': {
        'OHL': {
            'East': {
                'Brantford': 'Bulldogs',
                'Ottawa': "67's",
                'Peterborough': 'Petes',
                'Kingston': 'Frontenacs',
                'Oshawa': 'Generals'
            },
            'Central': {
                'Barrie': 'Colts',
                'North Bay': 'Battalion',
                'Niagara': 'IceDogs',
                'Sudbury': 'Wolves',
                'Brampton': 'Steelheads'
            },
            'Midwest': {
                'Guelph': 'Storm',
                'Kitchener': 'Rangers',
                'London': 'Knights',
                'Owen Sound': 'Attack',
                'Erie': 'Otters'
            },
            'West': {
                'Flint': 'Firebirds',
                'Windsor': 'Spitfires',
                'Soo': 'Greyhounds',
                'Saginaw': 'Spirit',
                'Sarnia': 'Sting'
            }
        },
        'WHL': {
            'Eastern': {
                'Prince Albert': 'Raiders',
                'Medicine Hat': 'Tigers',
                'Edmonton': 'Oil Kings',
                'Calgary': 'Hitmen',
                'Brandon': 'Wheat Kings',
                'Saskatoon': 'Blades',
                'Regina': 'Pats',
                'Red Deer': 'Rebels',
                'Moose Jaw': 'Warriors',
                'Lethbridge': 'Hurricanes',
                'Swift Current': 'Broncos'
            },
            'Western': {
                'Everett': 'Silvertips',
                'Penticton': 'Vees',
                'Prince George': 'Cougars',
                'Kelowna': 'Rockets',
                'Kamloops': 'Blazers',
                'Spokane': 'Chiefs',
                'Portland': 'Winterhawks',
                'Victoria': 'Royals',
                'Tri-City': 'Americans',
                'Seattle': 'Thunderbirds',
                'Wenatchee': 'Wild',
                'Vancouver': 'Giants'
            }
        },
        'QMJHL': {
            'Eastern': {
                'Moncton': 'Wildcats',
                'Chicoutimi': 'Sagueneens',
                'Newfoundland': 'Regiment',
                'Cape Breton': 'Eagles',
                'Quebec': 'Ramparts',
                'Charlottetown': 'Islanders',
                'Halifax': 'Mooseheads',
                'Saint John': 'Sea Dogs',
                'Rimouski': 'Oceanic',
                'Baie-Comeau': 'Drakkar'
            },
            'Western': {
                'Sherbrooke': 'Phoenix',
                'Blainville-Boisbriand': 'Armada',
                'Drummondville': 'Voltigeurs',
                'Rouyn-Noranda': 'Huskies',
                'Shawinigan': 'Cataractes',
                'Val-dOr': 'Foreurs',
                'Victoriaville': 'Tigres',
                'Gatineau': 'Olympiques'
            }

        }
    },
    'IIHF': {
        'North America': {
            'NA All': {
                'Canada': 'Canadians',
                'United States': ''
            }
        },
        'Europe': {
            'EU All': {
                'Sweden': '',
                'Denmark': '',
                'Germany': '',
                'Finland': '',
                'Switzerland': '',
                'Czechia': '',
                'France': '',
                'Slovakia': '',
                'Latvia': '',
                'Russia': ''
            }
        }
    }
}


class GraphicsItemWrapper(QObject):
    # Define a signal for property changes if needed
    posChanged = pyqtSignal(QPointF)

    def __init__(self, item, parent=None):
        super().__init__(parent)
        self._item = item

    @pyqtProperty(QPointF, notify=posChanged)
    def pos(self):
        return self._item.pos()

    @pos.setter
    def pos(self, value):
        self._item.setPos(value)
        self.posChanged.emit(value)


class TeamSelect(QMainWindow, FORM_CLASS):
    away_team_name = pyqtSignal(str, str)
    home_team_name = pyqtSignal(str, str)
    period_length = pyqtSignal(int)
    start = pyqtSignal()
    restart = pyqtSignal()
    shutdown = pyqtSignal()

    def __init__(self, parent=None):
        super(TeamSelect, self).__init__(parent)
        self.setupUi(self)

        self.ht_logo_scene = QGraphicsScene()
        self.ht_graphicsView.setScene(self.ht_logo_scene)
        self.at_logo_scene = QGraphicsScene()
        self.at_graphicsView.setScene(self.at_logo_scene)

        self.hl_comboBox.addItems(list(team_mapping.keys()))
        self.al_comboBox.addItems(list(team_mapping.keys()))

        self.pl_comboBox.addItems(['5 min', '10 min', '15 min', '20 min'])



    @pyqtSlot(str)
    def on_hl_comboBox_currentTextChanged(self, league_text):
        self.hc_comboBox.clear()
        self.hc_comboBox.addItems(list(team_mapping[str(league_text)].keys()))

    @pyqtSlot(str)
    def on_al_comboBox_currentTextChanged(self, league_text):
        self.ac_comboBox.clear()
        self.ac_comboBox.addItems(list(team_mapping[str(league_text)].keys()))

    @pyqtSlot(str)
    def on_hc_comboBox_currentTextChanged(self, conf_text):
        self.hd_comboBox.clear()
        league_text = str(self.hl_comboBox.currentText())
        print(league_text, conf_text)
        if league_text and conf_text:
            self.hd_comboBox.addItems(list(team_mapping[str(league_text)][str(conf_text)].keys()))

    @pyqtSlot(str)
    def on_ac_comboBox_currentTextChanged(self, conf_text):
        self.ad_comboBox.clear()
        league_text = str(self.al_comboBox.currentText())
        print(league_text, conf_text)
        if league_text and conf_text:
            self.ad_comboBox.addItems(list(team_mapping[str(league_text)][str(conf_text)].keys()))

    @pyqtSlot(str)
    def on_hd_comboBox_currentTextChanged(self, division_text):
        self.ht_comboBox.clear()
        league_text = str(self.hl_comboBox.currentText())
        conf_text = str(self.hc_comboBox.currentText())
        if league_text and conf_text and division_text:
            self.ht_comboBox.addItems(list(team_mapping[league_text][conf_text][division_text].keys()))

    @pyqtSlot(str)
    def on_ad_comboBox_currentTextChanged(self, division_text):
        self.at_comboBox.clear()
        league_text = str(self.al_comboBox.currentText())
        conf_text = str(self.ac_comboBox.currentText())
        if league_text and conf_text and division_text:
            self.at_comboBox.addItems(list(team_mapping[league_text][conf_text][division_text].keys()))

    def build_logo_path(self, league, city):
        return os.path.join(CURR_DIR, 'logos', league, city + '.png')

    @pyqtSlot(str)
    def on_ht_comboBox_currentTextChanged(self, team_name):
        self.ht_logo_scene.clear()
        if team_name:

            league_text = str(self.hl_comboBox.currentText())
            conf_text = str(self.hc_comboBox.currentText())
            div_text = str(self.hd_comboBox.currentText())
            team = team_mapping[league_text][conf_text][div_text][team_name]
            self.home_team_name.emit(team_name, team)
            img_path = self.build_logo_path(league_text, team_name)
            if os.path.isfile(img_path):
                pixmap = QPixmap(img_path)
                item = QGraphicsPixmapItem(pixmap)
                self.ht_logo_scene.addItem(item)

                self.ht_logo_scene.setSceneRect(QRectF(pixmap.rect()))
                self.ht_graphicsView.fitInView(item, Qt.KeepAspectRatio)
                self.ht_graphicsView.setAlignment(Qt.AlignCenter)

                frame_width = self.ht_logo_scene.width()
                frame_height = self.ht_logo_scene.height()

                # Initial position: Off-screen to the left
                wrapper = GraphicsItemWrapper(item)
                start_pos = QPointF(-item.boundingRect().width(), (frame_height - item.boundingRect().height()) / 2)
                end_pos = QPointF((frame_width - item.boundingRect().width()) / 2, (frame_height - item.boundingRect().height()) / 2)
                item.setPos(start_pos)

                # Setup Animation
                self.ht_graphicsView.animation = QPropertyAnimation(wrapper, b"pos")
                self.ht_graphicsView.animation.setDuration(500) # 0.5 seconds
                self.ht_graphicsView.animation.setStartValue(start_pos)
                self.ht_graphicsView.animation.setEndValue(end_pos) # Target position
                self.ht_graphicsView.animation.setEasingCurve(QEasingCurve.OutCubic)

                # Start animation
                self.ht_graphicsView.animation.start()
            else:
                print(f"Couldn't find file{img_path}")


    @pyqtSlot(str)
    def on_at_comboBox_currentTextChanged(self, team_name):
        self.at_logo_scene.clear()
        if team_name:
            league_text = str(self.al_comboBox.currentText())
            conf_text = str(self.ac_comboBox.currentText())
            div_text = str(self.ad_comboBox.currentText())
            team = team_mapping[league_text][conf_text][div_text][team_name]
            self.away_team_name.emit(team_name, team)
            img_path = self.build_logo_path(league_text, team_name)

            if os.path.isfile(img_path):
                pixmap = QPixmap(img_path)
                item = QGraphicsPixmapItem(pixmap)
                self.at_logo_scene.addItem(item)

                self.at_logo_scene.setSceneRect(QRectF(pixmap.rect()))
                self.at_graphicsView.fitInView(item, Qt.KeepAspectRatio)
                self.at_graphicsView.setAlignment(Qt.AlignCenter)

                frame_width = self.at_logo_scene.width()
                frame_height = self.at_logo_scene.height()

                # Initial position: Off-screen to the left
                wrapper = GraphicsItemWrapper(item)
                start_pos = QPointF(-item.boundingRect().width(), (frame_height - item.boundingRect().height()) / 2)
                end_pos = QPointF((frame_width - item.boundingRect().width()) / 2, (frame_height - item.boundingRect().height()) / 2)
                item.setPos(start_pos)

                # Setup Animation
                self.at_graphicsView.animation = QPropertyAnimation(wrapper, b"pos")
                self.at_graphicsView.animation.setDuration(500) # 0.5 seconds
                self.at_graphicsView.animation.setStartValue(start_pos)
                self.at_graphicsView.animation.setEndValue(end_pos) # Target position
                self.at_graphicsView.animation.setEasingCurve(QEasingCurve.OutCubic)

                # Start animation
                self.at_graphicsView.animation.start()
            else:
                print(f"Couldn't find file{img_path}")

    @pyqtSlot(str)
    def on_pl_comboBox_currentTextChanged(self, period_length):
        period_min = 5
        if period_length == '5 min':
            period_min = 5
        elif period_length == '10 min':
            period_min = 10
        elif period_length == '15 min':
            period_min = 15
        elif period_length == '20 min':
            period_min = 20

        self.period_length.emit(period_min)

    @pyqtSlot(bool)
    def on_start_pushButton_clicked(self):
        # start the game
        self.start.emit()

    @pyqtSlot(bool)
    def on_restart_pushButton_clicked(self):
        # restart system
        self.restart.emit()

    @pyqtSlot(bool)
    def on_shutdown_pushButton_clicked(self):
        # shutdown system
        self.shutdown.emit()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = TeamSelect()
    widget.show()
    sys.exit(app.exec())
