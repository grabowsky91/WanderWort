import speech_recognition as sr

class VoiceEngine:
    def __init__(self):
        self.recognizer = sr.Recognizer()

    def recognize(self, lang_code):
        with sr.Microphone() as source:
            self.recognizer.adjust_for_ambient_noise(source)
            try:
                audio = self.recognizer.listen(source, timeout=5)
                return self.recognizer.recognize_google(audio, language=lang_code)
            except:
                return None