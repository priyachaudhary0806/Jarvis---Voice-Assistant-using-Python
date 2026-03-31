import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
from openai import OpenAI

# pip install pocketsphinx


recognizer = sr.Recognizer()
engine = pyttsx3.init()

import os
newsapi =os.getenv("OPENAI_API_KEY")


def speak(text):
    engine.say(text)
    engine.runAndWait()
    
    
def aiProcess(command):

    import os
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY")),
     
 
    completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a virtual assistant name jarvis skilled in general task line alexa and google cloud"},
        {"role": "user", "content": command}
    ]
    )

    return completion.choices[0].message.content


def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")    
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        # song = c.lower().replace("play", "").strip()
        # link =  musiclibrary.music[song]
        link = musiclibrary.music.get(song)
        webbrowser.open(link) 
    
    elif "news" in c.lower():
        r = requests.get("https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}") 
        if r.status_code == 200:
            # parse the json response  
            data = r.json()
            # extract the articles
            articles = data.get('articles' , [])
            
            #print the headlines 
            for article  in articles:
                speak(article['title'])  
                
    else : 
        #let openAi han dle the request 
        output = aiProcess(c)
        speak(output) 
              
    
    
    
if __name__ == "__main__": 
    speak("initializing jarvis...")
    while True:
       # listen for the wakw word "jarvis"
       # obtain audio from the microphone
    
        r = sr.Recognizer()
        
        print("recognizing...")
        #recognise speech using sphinx
        try:
            with sr.Microphone() as source:
               print(" listening...!")
               audio = r.listen(source)
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                speak("ya")
                #listen for commmand 
                with sr.Microphone() as source:
                    print(" jarvis active..!")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    
                    processCommand(command)
                
        except sr.UnknownValueError:
            print("could not understand audio")
        except sr.RequestError as e:
            print("sphinx error; {0} ".format(e))
            