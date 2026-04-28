#!/usr/bin/env python

import sys
import time
import keyboard
import readchar
from grove.display.jhd1802 import JHD1802
from grove.grove_4_digit_display import Grove4DigitDisplay



converences = ['Eastern', 'Western']
divisions = {'Eastern': ['Atlantic', 'Metropolitan'],
    'Western': ['Central', 'Pacific']
}
teams = {
    'Atlantic': {
        'Toronto': 'Maple Leafs',
        'Montrial': 'Canadians',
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
        'New York': 'Islanders',
        'New York': 'Rangers',
        'Columbus': 'Blue Jackets',
        'Washington': 'Capitals',
        'Philadelphia': 'Flyers',
        'New Jersey': 'Devils'
    },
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


def select_team(lcd, current='', lvl=0):
    current_div = 'Atlantic'
    current_conf = 'Eastern'
    if current != '':
        # get division
        for div in teams.keys():
            if current in teams[div]:
                current_div = div
                for conf in divisions.keys():
                    if div in conf:
                        current_conf = conf
    
    if current == '':
        current = 'Toronto'
        
    while lvl < 3:
        print(current_conf + ', ' + current_div + ', ' + current)
        
        lcd.clear()
        lcd.home()
        if lvl == 0:
            lcd.write(str(current_conf))
        
        if lvl == 1:
            lcd.write(str(current_div))
            
        if lvl == 2:
            lcd.write(str(current))
            lcd.setCursor(1, 0)
            lcd.write(str(teams[current_div][current]))
        
        button = readchar.readchar()
        # button action
        if button == 'd':  # select
            lvl += 1
        elif button == 'a' and lvl > 0: # back
            lvl -= 1
        elif button == 'w':  # up
            if lvl == 0:
                conf_idx = list(divisions.keys()).index(current_conf)
                if conf_idx + 1 < len(divisions.keys()):
                    current_conf = list(divisions.keys())[conf_idx + 1]
                else:
                    current_conf = list(divisions.keys())[0]
                current_div = divisions[current_conf][0]
                current = list(teams[current_div].keys())[0]
            elif lvl == 1:
                div_idx = divisions[current_conf].index(current_div)
                if div_idx + 1 < len(divisions[current_conf]):
                    current_div = divisions[current_conf][div_idx + 1]
                else:
                    current_div = divisions[current_conf][0]
                current = list(teams[current_div].keys())[0]
            elif lvl == 2:
                team_idx = list(teams[current_div].keys()).index(current)
                if team_idx + 1 < len(teams[current_div]):
                    current = list(teams[current_div].keys())[team_idx + 1]
                else:
                    current = list(teams[current_div].keys())[0]
        elif button == 's':  # down
            if lvl == 0:
                conf_idx = list(divisions.keys()).index(current_conf)
                if conf_idx - 1 >= 0:
                    current_conf = list(divisions.keys())[conf_idx - 1]
                else:
                    current_conf = list(divisions.keys())[-1]
                current_div = divisions[current_conf][0]
                current = list(teams[current_div].keys())[0]
            elif lvl == 1:
                div_idx = divisions[current_conf].index(current_div)
                if div_idx - 1 >= 0:
                    current_div = divisions[current_conf][div_idx - 1]
                else:
                    current_div = divisions[current_conf][-1]
                current = list(teams[current_div].keys())[0]
            elif lvl == 2:
                team_idx = list(teams[current_div].keys()).index(current)
                if team_idx - 1 >= 0:
                    current = list(teams[current_div].keys())[team_idx - 1]
                else:
                    current = list(teams[current_div].keys())[-1]    
        
    time.sleep(0.2)
    return current


def init_lcd(lcd):
    lcd.setRGB(64, 64, 64)
    lcd.home()
    lcd.write('Select Team') 
    lcd.setCursor(1, 0)
    lcd.write('(use ASDF Keys)')
    time.sleep(1)
    
    

def main():
    # Grove - 16x2 LCD(White on Blue) connected to I2C port
    home_lcd = JHD1802(0x3E)
    
    init_lcd(home_lcd)
    main_time = Grove4DigitDisplay(22, 23)
    main_time.set_brightness(4)
    
    home_penalty = Grove4DigitDisplay(12, 13)
    home_penalty.set_brightness(4)
    home_penalty.clear()
    hp_min = 0
    hp_sec = 0
    
    away_penalty = Grove4DigitDisplay(5, 6)
    away_penalty.set_brightness(4)
    away_penalty.clear()
    ap_min = 0
    ap_sec = 0
    
        
    current = ''
    lvl = 0    
    main_min = 5
    main_sec = 0
    time_run = False
    main_time.show(main_min * 100 + main_sec)
    main_time.set_colon(1)
    
    count = 0
    deb = False
    while True:
        count += 1
        if keyboard.is_pressed('1') or current == '':
            print('select team')
            current = select_team(home_lcd, current, lvl)
            lvl = 2
            print(f'selected {current}')
            
        
        if keyboard.is_pressed('g') and not deb: 
            deb = True
            # start time
            time_run = True
            print('Time start')

        if keyboard.is_pressed('h') and not deb:
            deb =True
            # stop time
            time_run = False
            print('Time Stop')
            
        if keyboard.is_pressed('p') and not deb:
            deb = True
            if hp_min == 0 and hp_sec == 0:
                hp_min = 2
                hp_sec = 0
                home_penalty.show(hp_min * 100 + hp_sec)
                home_penalty.set_colon(1)
            else:
                hp_min = 0
                hp_sec = 0
                home_penalty.clear()
        
        if keyboard.is_pressed('q') and not deb:
            deb = True
            if ap_min == 0 and ap_sec == 0:
                ap_min = 2
                ap_sec = 0
                away_penalty.show(ap_min * 100 + ap_sec)
                away_penalty.set_colon(1)
            else:
                ap_min = 0
                ap_sec = 0
                away_penalty.clear()
        
        if keyboard.is_pressed('r') and not time_run and not deb:
            deb = True
            # reset time
            main_min = 5
            main_sec = 0
            main_time.show(main_min * 100 + main_sec)
            main_time.set_colon(1)
        
        if (deb and not keyboard.is_pressed('g') 
                and not keyboard.is_pressed('h')
                and not keyboard.is_pressed('p')
                and not keyboard.is_pressed('q') 
                and not keyboard.is_pressed('r')):
            deb = False
        
        if count % 10 == 0:
            if time_run:
                # Main time
                if main_sec == 0 and main_min > 0:
                    main_sec = 59
                    main_min -= 1 
                elif main_sec > 0:
                    main_sec -= 1
                else:
                    # times up
                    time_run = False
                    # sound buzzer
                main_time.show(main_min * 100 + main_sec)
                main_time.set_colon(1)
                print(f'{main_min:02d}:{main_sec:02d}                 ', end='\r')
                
                # Home Penalry
                if hp_min > 0 and hp_sec == 0:
                    hp_min -= 1
                    hp_sec = 59
                elif hp_sec > 0:
                    hp_sec -= 1
                
                if hp_min > 0 or hp_sec > 0:
                    home_penalty.show(hp_min * 100 + hp_sec)
                    home_penalty.set_colon(1)
                else:
                    home_penalty.clear()
                
                # Away Penalty
                if ap_min > 0 and ap_sec == 0:
                    ap_min -= 1
                    ap_sec = 59
                elif ap_sec > 0:
                    ap_sec -= 1
                
                if ap_min > 0 or ap_sec > 0:
                    away_penalty.show(ap_min * 100 + ap_sec)
                    away_penalty.set_colon(1)
                else:
                    away_penalty.clear()
                
            else:
                print(str('.' * ((count % 3) + 1) + '                 '), end='\r')
        time.sleep(0.1)
        
        if count >= 1000:
           count = 0
        
    
if __name__ == '__main__':
    main()
