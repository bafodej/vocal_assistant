import pyttsx3
import speech_recognition as sr
import pyaudio
import datetime

# Création  et initialisation du  moteur
engine = pyttsx3.init()
engine.setProperty('rate',180)

def parle(text):
    """
    Fait parler l'assistant à voix haute à partir d'une chaîne de texte.
    Utilise le moteur de synthèse vocale pyttsx3 initialisé en global.
    """
    engine.say(text)
    engine.runAndWait()



def ecoute():
    """
    Écoute le micro et retourne la commande vocale reconnue en texte.
    Utilise SpeechRecognition avec Google (fr-FR) si disponible,
    sinon essaie PocketSphinx. Retourne une chaîne vide en cas d'erreur.
    """
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        # Some type checkers or environments may not expose recognize_google on the Recognizer type.
        # Cast to Any and check for the attribute at runtime to avoid static "attribute unknown" errors.
        from typing import Any
        r_any = r  # type: Any
        if hasattr(r_any, "recognize_google"):
            # prefer Google (set language to French)
            commande = r_any.recognize_google(audio, language='fr-FR')
        elif hasattr(r_any, "recognize_sphinx"):
            # fallback to offline PocketSphinx if available
            commande = r_any.recognize_sphinx(audio)
        else:
            # No recognizer backend available
            raise AttributeError("Reconnaissance vocale non disponible")
        return commande
    except sr.UnknownValueError:
        parle("Je n'ai pas compris pouvez vous répeter ?")
        return ''
    except sr.RequestError:
        parle('pas de service')
        return ''


parle('Salut comment ca va? je suis votre assistant vocal ')
#print ("Ecoute =", ecoute())

while True:
    commande = ecoute().lower()
    if not commande:
        continue

    if 'bonjour' in commande:
        parle('bonjour , comment ça va ?')
    elif 'au revoir' in commande:
        parle('Au revoir')
        break
    elif 'heure' in commande:
        maintenant = datetime.datetime.now().strftime('%H:%M')
        parle('Il est :' + maintenant)