#!/usr/bin/env python

import time
from grove.display.jhd1802 import JHD1802
from grove.grove_4_digit_display import Grove4DigitDisplay

class HardwareInterface:
    def __init__(self):
        self.period_length = 5
        self.period = 1

        # Grove - 16x2 LCD(White on Blue) connected to I2C port
        self.home_lcd = JHD1802(0x3E)

        self.init_lcd(self.home_lcd)
        main_time = Grove4DigitDisplay(22, 23)
        main_time.set_brightness(4)

        self.home_penalty = Grove4DigitDisplay(12, 13)
        self.home_penalty.set_brightness(4)
        self.home_penalty.clear()
        self.hp_min = 0
        self.hp_sec = 0

        self.away_penalty = Grove4DigitDisplay(5, 6)
        self.away_penalty.set_brightness(4)
        self.away_penalty.clear()
        self.ap_min = 0
        self.ap_sec = 0

        self.main_min = self.period_length
        self.main_sec = 0
        self.time_run = False
        self.main_time.show(self.main_min * 100 + self.main_sec)
        self.main_time.set_colon(1)

        self.home_goals = 0
        self.away_goals = 0

    def init_lcd(self, lcd):
        lcd.setRGB(64, 64, 64)
        lcd.home()
        lcd.write('Select Team')
        time.sleep(1)

    def set_time(self, time: int):
        self.main_min = time
        self.main_sec = 0
        self.main_time.show(self.main_min * 100 + self.main_sec)
        self.main_time.set_colon(1)

    def set_home_penalty(self, min):
        self.hp_min = min
        self.hp_sec = 0
        self.home_penalty.show(self.hp_min * 100 + self.hp_sec)
        self.home_penalty.set_colon(1)

    def clear_home_penalty(self):
        self.hp_min = 0
        self.hp_sec = 0
        self.home_penalty.clear()

    def set_away_penalty(self, min):
        self.ap_min = min
        self.ap_sec = 0
        self.away_penalty.show(self.ap_min * 100 + self.ap_sec)
        self.away_penalty.set_colon(1)

    def clear_away_penalty(self):
        self.ap_min = 0
        self.ap_sec = 0
        self.away_penalty.clear()

    def set_home_team(self, city, team):
        self.home_lcd.write(city)
        self.home_lcd.setCursor(1, 0)
        self.home_lcd.write(team)

    def set_away_team(self, city, team):
        self.away_lcd.write(city)
        self.away_lcd.setCursor(1, 0)
        self.away_lcd.write(team)

    def start_clock(self):
        pass

    def pause_clock(self):
        pass

    def update_period(self):
        pass

    def start_next_period(self):
        self.period += 1
        self.update_period()
        self.set_time(self.period_length)

    def update_home_goal(self):
        pass

    def add_home_goal(self):
        self.home_goals += 1
        self.update_home_goal()

    def remove_home_goal(self):
        self.home_goals -= 1
        self.update_home_goal()

    def update_away_goal(self):
        pass

    def add_away_goal(self):
        self.away_goals +=1
        self.update_away_goal()

    def remove_away_goal(self):
        self.away_goals -= 1
        self.update_away_goal()

    def reset_game(self):
        self.pause_clock()
        self.set_time(self.period_length)
        self.period = 1
        self.update_period()
        self.home_goals = 0
        self.update_home_goal()
        self.away_goals = 0
        self.update_away_goal()
        self.clear_home_penalty()
        self.clear_away_penalty()






