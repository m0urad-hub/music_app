from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
import pygame
import os

# Initialize pygame mixer
pygame.mixer.init()

class MusicApp(App):
    kv_file = None

    def build(self):
        self.layout = BoxLayout(orientation="vertical", padding=10, spacing=10)

        # Status label
        self.status = Label(text="No song playing")
        self.layout.add_widget(self.status)

        # Song input
        self.song_input = TextInput(hint_text="Enter song name", multiline=False)
        self.layout.add_widget(self.song_input)

        # Buttons layout
        buttons_layout = BoxLayout(size_hint_y=None, height=50, spacing=10)

        # Play button
        play_button = Button(text="Play")
        play_button.bind(on_press=self.play_song)
        buttons_layout.add_widget(play_button)

        # Stop button
        stop_button = Button(text="Stop")
        stop_button.bind(on_press=self.stop_song)
        buttons_layout.add_widget(stop_button)

        self.layout.add_widget(buttons_layout)

        return self.layout

    def play_song(self, instance):
        song_name = self.song_input.text.strip()
        song_path = os.path.join("song", song_name + ".WAV")

        if os.path.exists(song_path):
            try:
                pygame.mixer.music.load(song_path)
                pygame.mixer.music.play()
                self.status.text = f"Playing: {song_name}"
            except Exception as e:
                self.status.text = f"Error playing song: {str(e)}"
        else:
            self.status.text = "Song not found in folder 'songs'"

    def stop_song(self, instance):
        pygame.mixer.music.stop()
        self.status.text = "Stopped"

if __name__ == "__main__":
    MusicApp().run()