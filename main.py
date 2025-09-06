import pyttsx3
import speech_recognition as sr
import random
import webbrowser
import datetime
from plyer import notification
import pyautogui
import wikipedia
import pywhatkit as pwk
import user_config
import smtplib

engine = pyttsx3.init()
# Types of Voices we can use via
voice = engine.getProperty('voices')
# Voice we can set , which the voices are in our system(laptop) manualy present
engine.setProperty('voices', voice[1].id)
# The speed it can speeak
engine.setProperty('rate', 210)

print("**********************************************************************************")
print("******************************      Virtual Assistant    *************************")

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def command():
    content = " "
    while content == " ":
        # obtain audio from the microphone
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Say Something!")
            audio = r.listen(source)
            
        try:
            #language = ta - tamil, en- english
            content = r.recognize_google(audio , language='en-ta')
            print("You Said.............. : "+ content)  
            # speak(content)                      
            
        except Exception as e:
            print("Please try again...")

    return content

def main_process():
    while True:
        request = command().lower()
        if "hello" in request:
            speak("Welcome, How can i help you.")
        elif "play music" in request:
            speak("Playing music")
            song = random.randint(1,3)
            if song == 1:
                webbrowser.open("https://www.youtube.com/watch?v=IARc_LBgQZE&pp=ygULdGFtaWwgc29uZ3M%3D")
            elif song == 2:
                webbrowser.open("https://www.youtube.com/watch?v=a7rCc_oMUhI&pp=ygUXdGFtaWwgcGlyYWkgdGhlZHVtIHNvbmc%3D")

            elif song == 3:
                webbrowser.open("https://www.youtube.com/watch?v=1F3hm6MfR1k&pp=ygULamFpbGVyIHNvbmc%3D")
        elif "say time" in request:
            now_time = datetime.datetime.now().strftime("%H:%M")
            speak("Current time is "+str(now_time))
            print(now_time)

        elif "say date" in request:
            now_date = datetime.datetime.now().strftime("%d:%m")
            speak("Current date is "+str(now_date))
            print(now_date)
        
        elif "new task" in request:
            task = request.replace("new task", "")
            task = task.strip()
            if task != "":
                speak("Adding task : "+ task)
                with open("todo.txt","a") as file:
                    file.write(task + "\n")
        elif "speak task" in request:
            with open("todo.txt","r") as file:
                speak("Work we have today is : "+ file.read())
        elif "show work" in request:
            with open("todo.txt","r") as file:
                task = file.read()
            notification.notify(
                title = "Today's Work",
                message = task
            )
        elif "open youtube" in request:
            webbrowser.open("www.youtube.com")
            speak("Opening Youtube")

        elif "open" in request:
            query = request.replace("open", "")
            pyautogui.press("super")
            pyautogui.typewrite(query)
            pyautogui.sleep(2)
            pyautogui.press("enter")
            speak(f"Opening {request} Sir")

        elif "wikipedia" in request:
            request = request.replace("jarvis", "")
            request = request.replace("search wikipedia", "")
            print(request)
            result = wikipedia.summary(request, sentences = 2)
            print(result)
            speak(result)

        elif "search google" in request:
            request = request.replace("jarvis", "")
            request = request.replace("search wikipedia", "")
            webbrowser.open("https://www.google.com/search?q="+ request)
        elif "send whatsapp" in request:
            pwk.sendwhatmsg("+910123567878", "Hi Hello", 2, 3,30)
        elif "send email" in request:
            s = smtplib.SMTP('smtp.gmail.com', 587)
            s.starttls()
            s.login("dhanushkvthakkolam@gmail.com", user_config.email_password)
            message = """
            Hii Hello 
            These is Just a process of Jarvis
            """
            s.sendmail("123","abc23", message)
            s.quit()
            speak("Email Sent Successfully")
        



main_process()
