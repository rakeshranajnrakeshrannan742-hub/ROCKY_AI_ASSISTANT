# Rocky Ai Assistant - voice assistant project

## SpeechRecognition library ko import kar rahe hain
# Isse hum microphone se user ki awaaz ko text mein badlenge
import speech_recognition as sr

# pyttsx3 library ko import kar rahe hain
# Isse computer hamare text ko awaaz mein bolega
import pyttsx3

# datetime module ko import kar rahe hain
# Isse hum current time aur date pata kar sakte hain
import datetime

# webbrowser module ko import kar rahe hain
# Isse hum Google aur YouTube jaise websites open kar sakte hain
import webbrowser

# pyttsx3 ka voice engine initialize kar rahe hain
# Engine computer ki voice ko control karta hai
engine = pyttsx3.init()

# speak naam ka function bana rahe hain
# Ye function diye gaye text ko computer se bulwayega
def speak(text):

    # Text ko voice engine ke andar bhej rahe hain
    engine.say(text)

    # Computer ki voice ko complete hone tak run kar rahe hain
    engine.runAndWait()


# listen naam ka function bana rahe hain
# Ye function microphone se user ki awaaz sunega
def listen():

    # Speech Recognizer ka object bana rahe hain
    # Ye awaaz ko samajhne mein help karega
    recognizer = sr.Recognizer()

    # Microphone ko input source ke roop mein open kar rahe hain
    with sr.Microphone() as source:
        # terminal me message show kar rahe hain
        print("listening... speak now!")

        #background noise ko adjust kar rahe hain
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("microphone ready! please speak.")

        #error handle karne ke liye try block use kar rahe hain
        try:


            # Microphone se user ki awaaz record kar rahe hain
            # Timeout 5 second aur maximum phrase 5 second hai
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

            # Google Speech Recognition se awaaz ko text mein badal rahe hain
            query = recognizer.recognise_google(audio)

            #user ne kya bola terminal me show kar rahe hain
            print("you said: ", query)

            #text ko lower case me convert karke return kar rahe hain
            return query.lower()

        #agar 5 second tak aawaj nhi mili toh ye error handle hoga 
        except sr.WaitTimeoutError:
            #terminal me message shorw kar rahe hain
            return ""

        #agar aawaj samajh nhi aayi toh ye error handle hoga
        except sr.UnknownValueError:
            #treminal me message show kar rahe hain
            print("could not understand your voice.")

            #empty text return kar rahe hain
            return ""
#assistant ko start karne ke liye welcomem message bol rahe hain
speak("hello! i am rocky ai assistant.")

#while true ka mtlb hai assistant baar-baar command sunta rahega
while True:
    #listen function call karke user ki command recieve kar rahe hain
    #command = listen()
    command = input("enter your command: ").lower()

    #agar user hello bole to assistant greeting dega
    if "hello" in command:

        #computer se hello bulwa rahe hain
        speak("hello! how can i help you?")

    #agar user assistant ka name puchhe 
    elif "your name" in command:

        #assistant apna name batayega
        speak("my name is rocky ai assistant.")

    #agar user time puchhe
    elif "time" in command:
        #current time ko hours aur minute ke format me le rahe hain
        current_time = datetime.datetime.now().strftime("%I:%M %p")

        #computer se current time bulwa rahe hain
        #speak("the time is " + current_time)
        
        #screen per current time dikha rahe hain
        print("The time is " + current_time)
              
    #agar user date puchhe 
    elif "date" in command:
        #current date ko day, month aur year me le rahe hain
        current_date = datetime.datetime.now().strftime("%D %B %Y")

        #computer se current date bulwa rahe hain
        #speak("today's date is " + current_date)

        #screen per current time dikha rahe hain
        print("Today's date is " + current_date)

    #agar user googl open karne ko bole
    elif "open google" in command:

        #google open hone ka message bol rahe hain
        #speak("opening google")
        
        #screen per message dikhayenge
        print("opening google")

        #browser me google website open kar rahe hain
        webbrowser.open("https://www.google.com")

    #agar user youtube open karne ko bole
    elif "open youtube" in command:

        #youtube open hone ka message bol rahe hain
        #speak("opening youtube")

        #screen per message dikhayenge
        print("opening youtube")

        #youtube open hone ko bol rahe hain
        webbrowser.open("https://www.youtube.com")

    #agar user whatsapp open karne ko bole
    elif "open whatsapp" in command:

        #whatsapp open hone ka message bol rahe hain
        #speak("opening whatsapp")

        #screen per message dikhayenge
        print("opening whatsapp")

        #whatsapp open hone ko bol rahe hain
        webbrowser.open("https://www.whatsapp.com")

    #agar user exit ya stop bole
    elif "exit" in command or "stop" in command:

        #assistant goodbye message bolega
        #speak("goodbye! have a nice day")
        
        #assistant goodbye message dikhayega
        print("goodbye! Rocky assistant is shutting down.")

        #break se while loop band ho jayega
        break
    
    #agar command mili hai lekin  koi condition match nhi hui
    elif command:
        #assistant unknown command ka message bolega
        speak("sorry, i don't know that command yet.")



