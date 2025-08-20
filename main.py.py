from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.screenmanager import ScreenManager, Screen
import random
from functools import partial
from kivy.uix.gridlayout import GridLayout
from kivy.core.window import Window 

MODES = ["Классика", "Взлом", "Сам не свой", "Падла"]

vid_podvoh = ["all", "only", "not", "diff"]

data_players = {}

# Генерация кода
def generation_code():
	code = ""
	for i in range(0, 4):
		code += str(random.randint(0,9))
	return code
	
def find_pros(pros):
	if pros < random.randint(0, 100):
		return False
	else:
		return True

# Экран меню
class MenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=50, spacing=20)
        
        title = Label(text="Шпион", font_size=100, size_hint_y=None, height=200)
        layout.add_widget(title)
        self.num_players = 4
        self.mode = 0
        
        self.players_label = Label(text=f"Количество игроков: {self.num_players}", font_size=55)
        
        #строка 1
        layout.add_widget(self.players_label)
        #self.mode_label = Label(text="Режим: Классика", font_size=50, size_hint=(1, None), halign='left', valign='top', text_size=(Window.width - 40, None), padding=(20, 20), size=(Window.width, 0))
        
        #строка 2
        mode_layout = BoxLayout(spacing=0)
        btn_minus_mode = Button(text="<", font_size=100, size_hint_x=0.3, size_hint_y=0.2)
        btn_minus_mode.bind(on_press=self.decrease_mode)
        btn_plus_mode = Button(text=">", font_size=100, size_hint_x=0.3, size_hint_y=0.2)
        btn_plus_mode.bind(on_press=self.increase_mode)
        mode_layout.add_widget(btn_minus_mode)
        self.mode_label = Label(text="Режим: Классика", font_size=55)
        mode_layout.add_widget(self.mode_label)
        mode_layout.add_widget(btn_plus_mode)
        layout.add_widget(mode_layout)
        
        #строка 4
        opis_layout = BoxLayout(spacing=50)
        self.opis_mode = Label(text="", font_size=40, size_hint=(2,None), halign='center', valign='top', text_size=(Window.width, None), padding=(20,20), size=(Window.width//2, 100))
        opis_layout.add_widget(self.opis_mode)
        layout.add_widget(opis_layout)
        
        #строка 5
        btn_layout = BoxLayout(spacing=50)
        btn_minus = Button(text="-игрок", font_size=30, size_hint_x=0.3, size_hint_y=0.3)
        btn_minus.bind(on_press=self.decrease_players)
        btn_plus = Button(text="+игрок", font_size=30, size_hint_x=0.3, size_hint_y=0.3)
        btn_plus.bind(on_press=self.increase_players)
        self.podvoh = False
        self.btn_podvoh = Button(text="Подвох: Выкл.", font_size=30, size_hint_x=0.3, size_hint_y=0.3)
        self.btn_podvoh.bind(on_press=self.config_podvoh)
        btn_layout.add_widget(btn_minus)
        btn_layout.add_widget(self.btn_podvoh)
        btn_layout.add_widget(btn_plus)
        layout.add_widget(btn_layout)
        
        #строка 6
        start_btn = Button(text="Начать игру", font_size=30, size_hint_y=None, height=200)
        start_btn.bind(on_press=self.start_game)
        layout.add_widget(start_btn)
        
        self.add_widget(layout)
        
    def config_podvoh(self, instance):
        if not self.podvoh:
            self.podvoh = True
            self.btn_podvoh.text = "Подвох: Вкл."
            self.opis_mode.text = "Включен Подвох:\nС шансом 10% в игре будет один из следующих подвохов:\nВсе шпионы\nИгра без шпионов\nВсе шпионы кроме одного\nУ всех разные локации"
        else:
            self.podvoh = False
            self.btn_podvoh.text = "Подвох: Выкл."
            self.opis_mode.text = "Подвох выключен"
    
    def increase_players(self, instance):
        if self.num_players < 12:
            self.num_players += 1
            self.players_label.text = f"Количество игроков: {self.num_players}"
    
    def decrease_players(self, instance):
        if self.num_players > 3:
            self.num_players -= 1
            self.players_label.text = f"Количество игроков: {self.num_players}"
            
    def increase_mode(self, instance):
        if self.mode < len(MODES)-1:
            self.mode += 1
            text = "Режим: " +MODES[self.mode]
            self.mode_label.text = text
            self.opis_mode.text = self.config_mode()
    
    def decrease_mode(self, instance):
        if self.mode > 0:
            self.mode -= 1
            text = "Режим: " +MODES[self.mode]#self.config_mode()
            self.mode_label.text = text
            self.opis_mode.text = self.config_mode()
            
    def config_mode(self):
    	mode = MODES[self.mode]
    	text = "Режим: " + mode + "\n"
    	if mode == "Сам не свой":
    		 text+= "Шпион получает фейковую локацию, но сам об этом не знает. Остальные правила подобны Классике."
    	if mode == "Классика":
    	    text += "Всем игрокам раздается локация, шпион этой локации не получает. Задача мирных: Найти шпиона, задавая друг другу вопросы, с вариантами ответов не более трех. Задача шпиона: Выжить или догадаться о локации."
    	if mode == "С подвохом":
    	    text += "Есть шанс 10% на подвох. Виды подвохов:\nВсе шпионы\nВсе шпионы кроме одного\nШпионов нет\nУ всех разные локации"
    	if mode == "Взлом":
    	    text+= "Все игроки кроме шпиона получают код из 4 чисел (они могут быть в разном порядке). Шпион знает лишь одно число из всего кода. Задача шпиона: выжить или отгадать все числа."
    	if mode == "Падла":
    		text+= "Появляется роль Падла. Он знает шпиона и локацию. Падла может защищать шпиона. Мирные побеждают если выгонят Падлу или Шпиона. Шпиону в этом режиме локацию называть не нужно."
    	return text
    
    def start_game(self, instance):
        # Выбираем случайную локацию и шпиона
        location = random.choice(LOCATIONS)
        spy_index = random.randint(0, self.num_players - 1)
        while True:
            padla_index = random.randint(0, self.num_players-1)
            if padla_index != spy_index:
                break
        
        # Передаем данные в игровой экран
        game_screen = self.manager.get_screen('game')
        game_screen.start_new_game(self.num_players, location, spy_index, self.mode, self.podvoh, padla_index)
        
        # Переключаемся на игровой экран
        self.manager.current = 'game'
        
# Экран окончания
class FinishScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.num_players = 0
        self.location = ""
        
    def demon_screen(self):
        layout = BoxLayout(orientation='vertical', padding=100, spacing=100)
        
        self.kik_label = Label(text="Изгнать", font_size=55)
        layout.add_widget(self.kik_label)
        btn_layout = GridLayout(cols=3, spacing=30, padding=10)
        btn_layout.bind(minimum_height=btn_layout.setter("height"))
        for i in range(1, self.num_players+1):
        	try:
        	    name = NAMES[i-1]
        	except:
        	    name = str(i) + " игрок"
        	btn = Button(text=name, font_size=30, size_hint_y=None, height=200)
        	btn.bind(on_press=partial(self.show_role, player=i))
        	btn_layout.add_widget(btn)
        
        layout.add_widget(btn_layout)
        
        self.add_widget(layout)
        
    def get_data(self, num_players, location, podvoh, mode, padla):
        self.num_players = num_players
        self.location = location
        self.mode = mode
        self.padla = padla
        self.podvoh = podvoh
        self.demon_screen()
        
    def finish_game(self, instance):
        self.manager.current = 'menu'
    
    def show_role(self, instance, player):
        # Показываем роль игрока во всплывающем окнe
        role = data_players[player]
        try:
        	name_izg = NAMES[player-1]
        except:
            name_izg = "Игрок " + str(player)
        role_text = f"{name_izg} - {role}\n"
        if role == "Шпион":
        	if self.mode != "Падла":
        	    role_text += "Попробуй отгадать "
        	    if self.mode == "Взлом":
        	        role_text += "код"
        	    else:
        	        role_text += "локацию"
        	else:
        	    try:
        	        pad = NAMES[self.padla]
        	    except:
        	        pad = "Игрок " +self.padla
        	    role_text += f"Вы с {pad} - Падла проиграли"
        elif role == "Падла":
            role_text += "Ты и Шпион проиграли"
        else:
        	shpion = 0
        	for i in data_players:
        		if data_players[i] == "Шпион":
        			shpion = i
        	try:
        	    name = NAMES[shpion-1]
        	except:
        	    name = "Игрок " + str(shpion)
        	role_text += f"{name} - Шпион победил"
        	if self.mode == "Падла":
        	    try:
        	        name = NAMES[self.padla]
        	    except:
        	        name = "Игрок " + str(self.padla)
        	    role_text += f"\n{name} - Падла победил"
        if self.podvoh:
            role_text = "В этой игре был подвох:\n"
            if self.podvoh == "all":
                role_text += "Все шпионы"
            elif self.podvoh == "only":
                for i in data_players:
                    if data_players[i] == "Мирный":
                        shpion = i
                try:
                    name = NAMES[shpion-1]
                except:
                    name = "Игрок " + str(shpion)
                role_text += f"Все шпионы кроме {name}"
            elif self.podvoh == "diff":
                if self.mode == "Взлом":
                    role_text += "У всех был разный код"
                else:
                    role_text += "У всех была разная локация"
            else:
                role_text += "В игре не было шпиона"
        
        popup = Popup(title=f"Изгнан {name_izg}", content=Label(text=role_text, font_size=40),
                     size_hint=(0.6, 0.2))
        popup.open()
        
        # После закрытия попапа переходим в меню
        d = self.finish_game
        if "Попробуй отгадать" in role_text:
            d = self.demon_loc
        popup.bind(on_dismiss=d)
    def finish_game(self, instance):
    	self.manager.current = 'menu'
    def demon_loc(self, instance):
            t = "Локация: " 
            if self.mode == "Взлом":
                t = "Код: "
            t +=self.location
            popu = Popup(title="", content=Label(text=t, font_size=40), size_hint=(0.6, 0.2))
            popu.open()
            popu.bind(on_dismiss=self.finish_game)

# Экран Раздачи
class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.layout = BoxLayout(orientation='vertical', padding=100, spacing=100)
        self.add_widget(self.layout)
        
        self.current_player = 0
        self.num_players = 0
        self.location = ""
        self.spy_index = -1
    
    def start_new_game(self, num_players, location, spy_index, mode, podvoh, padla):
        self.num_players = num_players
        self.location = location
        self.mode = MODES[mode]
        if self.mode == "Взлом":
        	self.location = generation_code()
        if podvoh and find_pros(10):
            self.podvoh = random.choice(vid_podvoh)
        else:
            self.podvoh = False
        self.padla = False
        if self.mode == "Падла":
            self.padla = padla
        self.spy_index = spy_index
        self.current_player = 0
        self.layout.clear_widgets()
        self.show_player_screen()
    
    def show_player_screen(self):
        self.layout.clear_widgets()
        
        if self.current_player < self.num_players:
            try:
                name = NAMES[self.current_player]
            except:
                name = "Игрок " + str(self.current_player+1)
            label = Label(text=name, font_size=70)
            self.layout.add_widget(label)
            
            btn = Button(text="Показать роль", font_size=45, size_hint_y=None, height=150)
            btn.bind(on_press=self.show_role)
            self.layout.add_widget(btn)
        else:
            # Все игроки получили роли - возвращаемся в меню
            game_screen = self.manager.get_screen('finish')
            game_screen.get_data(self.num_players, self.location, self.podvoh, self.mode, self.padla)
            self.manager.current = 'finish'
    
    def show_role(self, instance):
        # Показываем роль игрока во всплывающем окне
        location = False
        if self.current_player == self.spy_index:
            role = "Шпион"
        elif self.current_player == self.padla and self.mode == "Падла":
            role = "Падла"
            location = self.location
        else:
            location = self.location
            role = "Мирный"
            
        if self.podvoh == "all":
            location = False
            role = "Шпион"
        elif self.podvoh == "only":
            if not location:
                location = self.location
                role = "Мирный"
            else:
                location = False
                role = "Шпион"
        elif self.podvoh == "not":
                location = self.location
                role = "Мирный"
        elif self.podvoh == "diff" and location:
                if self.mode != "Взлом":
                    while True:
                        l = random.choice(LOCATIONS)
                        if l != self.location:
                            location = l
                            break
                else:
                    location = generation_code()
                
        if not location and role == "Шпион":
            if self.mode == "Сам не свой":
            	while True:
            		l = random.choice(LOCATIONS)
            		if l != self.location:
            			location = l
            			break
            
        if not location:
        	if self.mode != "Взлом":
        		role_text = "Ты ШПИОН!\nТы не знаешь локацию."
        		if self.mode != "Падла":
        		    role_text += "\nПопытайся выяснить её, задавая вопросы."
        	else:
        		num = self.location[random.randint(0, len(self.location)-1)]
        		role_text = f"Ты ШПИОН!\nОт кода ты знаешь лишь число {num}.\nПопытайся выяснить код, задавая вопросы."
        else:
        	if self.mode != "Взлом":
        		role_text = f"Локация: {location}\nОтвечай и задавай вопросы не сдавая локацию."
        	else:
        		location = ''.join(random.sample(location, len(location)))
        		role_text = f"Код: {location}\nГовори факты про код не выдвая его цифры."
        	if role == "Падла":
        	    try:
        	        shpion = NAMES[self.spy_index]
        	    except:
        	        shpion = "Игрок " + str(self.spy_index+1)
        	    role_text = f"Ты Падла\nЛокация: {location}\nШпион - {shpion}\nЗащити своего Шпиона не выдавая ваши роли."
        
        popup = Popup(title=f"Игрок {self.current_player + 1}",
                     content=Label(text=role_text, font_size=30),
                     size_hint=(0.8, 0.2))
        popup.open()
        
        data_players[self.current_player+1] = role
        
        # После закрытия попапа переходим к следующему игроку
        popup.bind(on_dismiss=self.next_player)
    
    def next_player(self, instance):
        self.current_player += 1
        self.show_player_screen()

class SpyGameApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(MenuScreen(name='menu'))
        sm.add_widget(GameScreen(name='game'))
        sm.add_widget(FinishScreen(name='finish'))
        return sm

LOCATIONS = ["Дом", "Улица", "Пляж", "Сарай", "Клуб", "Отель", "Аэропорт", "Вокзал", "Кафе", "Ресторан", "Парк", "Рынок", "Гараж", "Склад", "Бар", "Офис", "Кинотеатр", "Больница", "Школа", "Университет", "Музей", "Библиотека", "Торговый центр", "Автобус", "Метро", "Парковка", "Мост", "Порт", "Лодка", "Яхта", "Ферма", "Лес", "Гора", "Пещера", "Остров", "Река", "Озеро", "Бассейн", "Спортзал", "Стадион", "Церковь", "Кладбище", "Театр", "Цирк", "Зоопарк", "Овощебаза", "Завод", "Лаборатория", "Аптека", "Магазин", "Супермаркет", "Банк", "Оружейная", "Тюрьма", "Полиция", "Казино", "Боулинг", "Бильярдная", "Сауна", "Парикмахерская", "Салон красоты", "Автомойка", "Шиномонтаж", "АЗС", "Авторынок", "Вертолёт", "Самолёт", "Поезд", "Такси", "Подвал", "Чердак", "Крыша", "Балкон", "Лифт", "Туннель", "Шахта", "Стройка", "Дача", "Коттедж", "Особняк", "Хостел", "Общежитие", "Казарма", "Бункер", "Ангар", "Пирс", "Ярмарка", "Фестиваль", "Концерт", "Выставка", "Конференция", "Организация", "Агентство", "Караоке", "Площадь", "Переулок", "Набережная", "Мансарда", "Терраса", "Оранжерея", "Котельная", "Подземелье", "Катакомбы", "Квартира", "Офисный центр"]

if __name__ == '__main__':
    SpyGameApp().run()