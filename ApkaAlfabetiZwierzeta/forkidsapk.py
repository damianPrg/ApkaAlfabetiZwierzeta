# Importowanie niezbędnych modułów z Kivy
import kivy
from kivy.app import App
from kivy.uix.gridlayout import GridLayout # Do tworzenia układu siatki
from kivy.uix.button import Button  # Do tworzenia przycisków
from kivy.uix.image import Image # Do wyświetlania obrazków
from kivy.core.audio import SoundLoader # Do ładowania i odtwarzania dźwięków
from kivy.uix.screenmanager import ScreenManager, Screen  # Do zarządzania ekranami
from kivy.core.window import Window # Do ustawienia rozmiaru okna

# Określenie minimalnej wersji Kivy
kivy.require('2.1.0')

# Lista z literami alfabetu, obrazkami i dźwiękami
alphabet = [
    {"name": "A", "image":r"D:\pythonprg\alphabet\pictures\a.jpg", "sound": r"D:\pythonprg\alphabet\sound\A.mp3"},
    {"name": "B", "image":r"D:\pythonprg\alphabet\pictures\b.jpg", "sound": r"D:\pythonprg\alphabet\sound\B.mp3"},
    {"name": "C", "image":r"D:\pythonprg\alphabet\pictures\c.jpg", "sound": r"D:\pythonprg\alphabet\sound\C.mp3"},
    {"name": "D", "image":r"D:\pythonprg\alphabet\pictures\d.jpg", "sound": r"D:\pythonprg\alphabet\sound\D.mp3"},
    {"name": "E", "image":r"D:\pythonprg\alphabet\pictures\e.jpg", "sound": r"D:\pythonprg\alphabet\sound\E.mp3"},
    {"name": "F", "image":r"D:\pythonprg\alphabet\pictures\f.jpg", "sound": r"D:\pythonprg\alphabet\sound\F.mp3"},
    {"name": "G", "image":r"D:\pythonprg\alphabet\pictures\g.jpg", "sound": r"D:\pythonprg\alphabet\sound\G.mp3"},
    {"name": "H", "image":r"D:\pythonprg\alphabet\pictures\h.jpg", "sound": r"D:\pythonprg\alphabet\sound\H.mp3"},
    {"name": "I", "image":r"D:\pythonprg\alphabet\pictures\i.jpg", "sound": r"D:\pythonprg\alphabet\sound\I.mp3"},
    {"name": "J", "image":r"D:\pythonprg\alphabet\pictures\j.jpg", "sound": r"D:\pythonprg\alphabet\sound\J.mp3"},
    {"name": "K", "image":r"D:\pythonprg\alphabet\pictures\k.jpg", "sound": r"D:\pythonprg\alphabet\sound\K.mp3"},
    {"name": "L", "image":r"D:\pythonprg\alphabet\pictures\l.jpg", "sound": r"D:\pythonprg\alphabet\sound\L.mp3"},
    {"name": "M", "image":r"D:\pythonprg\alphabet\pictures\m.jpg", "sound": r"D:\pythonprg\alphabet\sound\M.mp3"},
    {"name": "N", "image":r"D:\pythonprg\alphabet\pictures\n.jpg", "sound": r"D:\pythonprg\alphabet\sound\N.mp3"},
    {"name": "O", "image":r"D:\pythonprg\alphabet\pictures\o.jpg", "sound": r"D:\pythonprg\alphabet\sound\O.mp3"},
    {"name": "P", "image":r"D:\pythonprg\alphabet\pictures\p.jpg", "sound": r"D:\pythonprg\alphabet\sound\P.mp3"},
    {"name": "Q", "image":r"D:\pythonprg\alphabet\pictures\q.jpg", "sound": r"D:\pythonprg\alphabet\sound\Q.mp3"},
    {"name": "R", "image":r"D:\pythonprg\alphabet\pictures\r.jpg", "sound": r"D:\pythonprg\alphabet\sound\R.mp3"},
    {"name": "S", "image":r"D:\pythonprg\alphabet\pictures\s.jpg", "sound": r"D:\pythonprg\alphabet\sound\S.mp3"},
    {"name": "T", "image":r"D:\pythonprg\alphabet\pictures\t.jpg", "sound": r"D:\pythonprg\alphabet\sound\T.mp3"},
    {"name": "U", "image":r"D:\pythonprg\alphabet\pictures\u.jpg", "sound": r"D:\pythonprg\alphabet\sound\U.mp3"},
    {"name": "V", "image":r"D:\pythonprg\alphabet\pictures\v.jpg", "sound": r"D:\pythonprg\alphabet\sound\V.mp3"},
    {"name": "W", "image":r"D:\pythonprg\alphabet\pictures\w.jpg", "sound": r"D:\pythonprg\alphabet\sound\W.mp3"},
    {"name": "X", "image":r"D:\pythonprg\alphabet\pictures\x.jpg", "sound": r"D:\pythonprg\alphabet\sound\X.mp3"},
    {"name": "Y", "image":r"D:\pythonprg\alphabet\pictures\y.jpg", "sound": r"D:\pythonprg\alphabet\sound\Y.mp3"},
    {"name": "Z", "image":r"D:\pythonprg\alphabet\pictures\z.jpg", "sound": r"D:\pythonprg\alphabet\sound\Z.mp3"},

]

# Lista z nazwami zwierząt, obrazkami i dźwiękami
animals = [
    {"name": "Pies", "image": r"D:\pythonprg\ApkaZwierzeta\photos\pies.jpg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\dog.wav"},
    {"name": "Kot", "image": r"D:\pythonprg\ApkaZwierzeta\photos\kot.jpg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\cat.wav"},
    {"name": "Krowa", "image": r"D:\pythonprg\ApkaZwierzeta\photos\krowa.jpg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\cowS.mp3"},
    {"name": "Koń", "image": r"D:\pythonprg\ApkaZwierzeta\photos\koń.jpg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\horseS.mp3"},
    {"name": "Słoń", "image": r"D:\pythonprg\ApkaZwierzeta\photos\slon.jpg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\elephantS.mp3"},
    {"name": "Lew", "image": r"D:\pythonprg\ApkaZwierzeta\photos\lew.jpg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\lion.mp3"},
    {"name": "Osioł", "image": r"D:\pythonprg\ApkaZwierzeta\photos\donkey.jpg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\donkeyS.mp3"},
    {"name": "Orzeł", "image": r"D:\pythonprg\ApkaZwierzeta\photos\eagle.jpg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\eagleS.mp3"},
    {"name": "Foka", "image": r"D:\pythonprg\ApkaZwierzeta\photos\ok.jpg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\okS.mp3"},
    {"name": "Kogut", "image": r"D:\pythonprg\ApkaZwierzeta\photos\kogut.jpg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\cockS.mp3"},
    {"name": "Wilk", "image": r"D:\pythonprg\ApkaZwierzeta\photos\wilk.jpeg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\wolfS.mp3"},
    {"name": "Kaczka", "image": r"D:\pythonprg\ApkaZwierzeta\photos\duck.jpg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\duckS.mp3"},
    {"name": "Świnia", "image": r"D:\pythonprg\ApkaZwierzeta\photos\swinia.jpg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\pigS.mp3"},
    {"name": "Małpa", "image": r"D:\pythonprg\ApkaZwierzeta\photos\malpa.jpeg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\monkeyS.mp3"},
    {"name": "Niedzwiedź", "image": r"D:\pythonprg\ApkaZwierzeta\photos\iedzwiedz.jpg", "sound": r"D:\pythonprg\ApkaZwierzeta\sounds\earS.mp3"},
]


# Ekran do wyświetlania alfabetu
class AlphabetScreen(Screen):
    def __init__(self, **kwargs):
        Window.size = (980, 870) # Ustawienie rozmiaru okna aplikacji
        super(AlphabetScreen, self).__init__(**kwargs)
        # Tworzenie układu siatki (GridLayout)
        layout = GridLayout(cols=6, spacing=10, padding=20)

        # Dodanie przycisków dla każdej litery alfabetu
        for letter in alphabet:
            btn = Button(
                background_normal=letter["image"], # Ustawienie obrazu jako tła przycisku
                size_hint=(None, None),
                size=(145, 145) # Ustawienie rozmiaru przycisku
            )
            # Wiązanie akcji kliknięcia przycisku z funkcją odtwarzającą dźwięk
            btn.bind(on_release=lambda instance, a=letter: self.play_sound(a["sound"]))
            layout.add_widget(btn)

        # Dodanie przycisku przejścia na ekran zwierząt
        switch_btn = Button(text="Zwierzęta", size_hint=(None, None), size=(100, 50))
        switch_btn.bind(on_release=self.switch_to_animals)
        layout.add_widget(switch_btn)

        # Dodanie układu do ekranu
        self.add_widget(layout)

    # Funkcja do odtwarzania dźwięku
    def play_sound(self, sound_file):
        sound = SoundLoader.load(sound_file)
        if sound:
            sound.play()

    # Funkcja przełączająca na ekran zwierząt
    def switch_to_animals(self, instance):
        self.manager.current = 'animals'


# Ekran do wyświetlania zwierząt
class AnimalsScreen(Screen):
    def __init__(self, **kwargs):
        super(AnimalsScreen, self).__init__(**kwargs)
        # Tworzenie układu siatki (GridLayout)
        layout = GridLayout(cols=5, spacing=10, padding=20)

        # Dodanie przycisków dla każdego zwierzęcia
        for animal in animals:
            btn = Button(
                background_normal=animal["image"], # Ustawienie obrazu jako tła przycisku
                size_hint=(None, None),
                size=(180, 180) # Ustawienie rozmiaru przycisku
            )
            # Wiązanie akcji kliknięcia przycisku z funkcją odtwarzającą dźwięk
            btn.bind(on_release=lambda instance, a=animal: self.play_sound(a["sound"]))
            layout.add_widget(btn)

        # Dodanie przycisku przejścia na ekran alfabetu
        switch_btn = Button(text="Alfabet", size_hint=(None, None), size=(100, 50))
        switch_btn.bind(on_release=self.switch_to_alphabet)
        layout.add_widget(switch_btn)

        # Dodanie układu do ekranu
        self.add_widget(layout)

    # Funkcja do odtwarzania dźwięku
    def play_sound(self, sound_file):
        sound = SoundLoader.load(sound_file)
        if sound:
            sound.play()

    # Funkcja przełączająca na ekran alfabetu
    def switch_to_alphabet(self, instance):
        self.manager.current = 'alphabet'

# Główna aplikacja
class MyApp(App):
    def build(self):
        # Utworzenie ScreenManagera
        sm = ScreenManager()

        # Dodanie ekranów do ScreenManagera
        sm.add_widget(AlphabetScreen(name='alphabet'))
        sm.add_widget(AnimalsScreen(name='animals'))

        return sm

# Uruchomienie aplikacji
if __name__ == "__main__":
    MyApp().run()