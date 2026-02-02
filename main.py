import threading
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty
from dictionary_data import TOURIST_DICT
from speech_module import VoiceEngine

class WanderWortRoot(BoxLayout):
    result_text = StringProperty("Ожидание...")
    status_label = StringProperty("Словарь готов")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.voice_engine = VoiceEngine()

    def handle_translation(self, text):
        text = text.lower().strip()
        res = TOURIST_DICT["de_ru"].get(text) or TOURIST_DICT["ru_de"].get(text)
        
        if res:
            self.result_text = res.upper()
            self.status_label = "Перевод найден"
        else:
            self.result_text = "Нет в словаре"
            self.status_label = "Попробуйте другое слово"

    def start_listening(self, lang):
        self.status_label = "Слушаю..."
        threading.Thread(target=self._async_speech, args=(lang,)).start()

    def _async_speech(self, lang):
        recognized = self.voice_engine.recognize(lang)
        if recognized:
            self.handle_translation(recognized)
        else:
            self.status_label = "Ошибка звука"

class WanderWortApp(App):
    def build(self):
        return WanderWortRoot()

if __name__ == "__main__":
    WanderWortApp().run()