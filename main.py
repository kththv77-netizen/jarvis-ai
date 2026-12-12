import os
import requests
import threading

from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView


class JarvisApp(App):

    def build(self):
        self.history = []

        layout = BoxLayout(
            orientation="vertical",
            padding=12,
            spacing=10
        )

        layout.add_widget(Label(
            text="[b]J.A.R.V.I.S[/b]\nYour personal AI",
            markup=True,
            font_size=26,
            size_hint_y=None,
            height=90
        ))

        self.api_key = TextInput(
            hint_text="Enter your Gemini API key",
            password=True,
            multiline=False,
            size_hint_y=None,
            height=50
        )

        layout.add_widget(self.api_key)

        self.chat = Label(
            text="JARVIS: Hello! I'm ready.",
            size_hint_y=None,
            halign="left",
            valign="top"
        )

        self.chat.bind(texture_size=self.update_size)

        scroll = ScrollView()
        scroll.add_widget(self.chat)
        layout.add_widget(scroll)

        self.message = TextInput(
            hint_text="Talk to Jarvis...",
            multiline=False,
            size_hint_y=None,
            height=55
        )

        layout.add_widget(self.message)

        button = Button(
            text="SEND",
            size_hint_y=None,
            height=55
        )

        button.bind(on_press=self.send_message)
        layout.add_widget(button)

        return layout

    def update_size(self, instance, size):
        instance.size = size
        instance.text_size = (self.root.width - 40, None)

    def send_message(self, instance):
        msg = self.message.text.strip()
        key = self.api_key.text.strip()

        if not msg or not key:
            return

        self.message.text = ""

        self.chat.text += "\n\nYOU: " + msg + "\nJARVIS: Thinking..."

        threading.Thread(
            target=self.ask_ai,
            args=(msg, key),
            daemon=True
        ).start()

    def ask_ai(self, msg, key):
        try:
            url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"

            data = {
                "contents": self.history + [
                    {"role": "user", "parts": [{"text": msg}]}
                ]
            }

            response = requests.post(
                url,
                headers={
                    "Content-Type": "application/json",
                    "x-goog-api-key": key
                },
                json=data,
                timeout=60
            )

            result = response.json()

            answer = result["candidates"][0]["content"]["parts"][0]["text"]

            self.history.extend([
                {"role": "user", "parts": [{"text": msg}]},
                {"role": "model", "parts": [{"text": answer}]}
            ])

        except Exception as e:
            answer = "Connection error: " + str(e)

        Clock.schedule_once(
            lambda dt: self.show_answer(answer)
        )

    def show_answer(self, answer):
        self.chat.text += "\n\nJARVIS: " + answer


JarvisApp().run()
