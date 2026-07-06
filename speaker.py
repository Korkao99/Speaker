import pyttsx3

def speak_summary(summary_text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 150)
    engine.say(summary_text)
    engine.runAndWait()
