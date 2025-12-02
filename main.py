import requests
from functions.online_ops import find_my_ip, get_latest_news, get_random_advice, get_random_joke, get_trending_movies, get_weather_report, play_on_youtube, search_on_google, search_on_wikipedia, send_email, send_whatsapp_message
import pyttsx3
import speech_recognition as sr
from decouple import config
from datetime import datetime
import time
from functions.os_ops import open_calculator, open_camera, open_cmd, open_notepad, open_discord
from random import choice
from utils import opening_text
from pprint import pprint
from audio_handler import get_audio_input, recognize_audio
from colorama import Fore, Back, Style, init

# Initialize colorama for Windows compatibility
init(autoreset=True)


USERNAME = config('USER')
BOTNAME = config('BOTNAME')


engine = pyttsx3.init('sapi5')

# Set Rate
engine.setProperty('rate', 190)

# Set Volume
engine.setProperty('volume', 1.0)

# Set Voice (Female) - with error handling
try:
    voices = engine.getProperty('voices')
    print(f"Available voices: {len(voices)}")  # Debug output
    if len(voices) > 1:
        engine.setProperty('voice', voices[1].id)  # Female voice
        print(f"Set voice to: {voices[1].name}")  # Debug output
    else:
        engine.setProperty('voice', voices[0].id)  # Fallback to first voice
        print(f"Set voice to: {voices[0].name}")  # Debug output
except Exception as e:
    print(f"Warning: Could not set voice: {e}")


# Text to Speech Conversion
def speak(text):
    """Used to speak whatever text is passed to it"""
    try:
        print(f"Speaking: {text}")  # Debug output
        engine.say(text)
        engine.runAndWait()
        # Small delay to ensure audio completes
        time.sleep(0.5)
        print(f"Finished speaking: {text}")  # Debug output
    except Exception as e:
        print(f"Error speaking: {e}")


# Greet the user
def greet_user():
    """Greets the user according to the time"""
    
    hour = datetime.now().hour
    if (hour >= 6) and (hour < 12):
        speak(f"Good Morning {USERNAME}")
    elif (hour >= 12) and (hour < 16):
        speak(f"Good afternoon {USERNAME}")
    elif (hour >= 16) and (hour < 19):
        speak(f"Good Evening {USERNAME}")
    else:
        speak(f"Good Night {USERNAME}")
    
    # Always speak the bot introduction
    speak(f"I am {BOTNAME}. How may I assist you?")


# Takes Input from User
def take_user_input():
    """Takes user inputis , recognizes it using Speech Recognition module and converts it into text"""
    
    # Try to get audio input from microphone
    audio, recognizer = get_audio_input()
    
    if audio is not None:
        # Audio was successfully captured
        query = recognize_audio(audio, recognizer)
        
        if query != 'None':
            # Successfully recognized speech
            if not 'exit' in query or 'stop' in query:
                speak(choice(opening_text))
            else:
                hour = datetime.now().hour
                if hour >= 21 and hour < 6:
                    speak("Good night sir, take care!")
                else:
                    speak('Have a good day sir!')
                exit()
            return query
        else:
            # Could not recognize speech
            speak('Sorry, I could not understand. Could you please say that again?')
            return 'None'
    else:
        # No microphone available - fall back to text input
        print("Microphone not available. Falling back to text input.")
        print("Please type your command: ", end="")
        try:
            query = input().lower()
        except EOFError:
            # EOF reached (piped input or redirected), exit gracefully
            print("\nNo more input. Exiting...")
            exit()
        
        if query and query not in ['exit', 'stop']:
            speak(choice(opening_text))
        elif query in ['exit', 'stop']:
            hour = datetime.now().hour
            if hour >= 21 and hour < 6:
                speak("Good night sir, take care!")
            else:
                speak('Have a good day sir!')
            exit()
        
        return query


if __name__ == '__main__':
    greet_user()
    while True:
        query = take_user_input().lower()

        if 'open notepad' in query:
            open_notepad()

        elif 'open discord' in query:
            open_discord()

        elif 'open command prompt' in query or 'open cmd' in query:
            open_cmd()

        elif 'open camera' in query:
            open_camera()

        elif 'open calculator' in query:
            open_calculator()

        elif 'ip address' in query:
            ip_address = find_my_ip()
            speak(f'Your IP Address is {ip_address}.\n For your convenience, I am printing it on the screen sir.')
            print(f"\n{Fore.WHITE}{Back.BLUE}═══════════════════════════════════════{Style.RESET_ALL}")
            print(f"{Fore.WHITE}{Back.BLUE}        Your Public IP Address         {Style.RESET_ALL}")
            print(f"{Fore.WHITE}{Back.BLUE}═══════════════════════════════════════{Style.RESET_ALL}")
            print(f"{Fore.LIGHTGREEN_EX}{ip_address}{Style.RESET_ALL}")
            print(f"{Fore.WHITE}{Back.BLUE}═══════════════════════════════════════{Style.RESET_ALL}\n")

        elif 'wikipedia' in query:
            try:
                speak('What do you want to search on Wikipedia, sir?')
                search_query = take_user_input().lower()
                
                if search_query == 'None' or not search_query:
                    speak("No search query provided. Please try again.")
                else:
                    speak('Searching Wikipedia, please wait...')
                    results = search_on_wikipedia(search_query)
                    
                    if results and "Error" not in results and "could not find" not in results.lower():
                        speak(f"According to Wikipedia, {results}")
                    else:
                        speak(results)
                    
                    speak("For your convenience, I am printing it on the screen sir.")
                    print(f"\n{Fore.CYAN}{Back.BLACK}═══════════════════════════════════════{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}{Back.BLACK}Wikipedia Search Results for '{search_query}'{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}{Back.BLACK}═══════════════════════════════════════{Style.RESET_ALL}")
                    print(f"{Fore.YELLOW}{results}{Style.RESET_ALL}\n")
            except Exception as e:
                print(f"Error during Wikipedia search: {e}")
                speak("Sorry, I encountered an error while searching Wikipedia.")

        elif 'youtube' in query:
            try:
                speak('What do you want to play on Youtube, sir?')
                video = take_user_input().lower()
                
                if video == 'None' or not video:
                    speak("No video title provided. Please try again.")
                else:
                    speak(f'Playing {video} on YouTube. Opening your browser.')
                    result = play_on_youtube(video)
                    
                    if "Error" not in result:
                        print(f"\n{Fore.LIGHTMAGENTA_EX}{Back.BLACK}▶ YouTube Video: {video}{Style.RESET_ALL}")
                        print(f"{Fore.CYAN}Opening YouTube in your browser...{Style.RESET_ALL}\n")
                    else:
                        speak(result)
                        print(f"{Fore.RED}Error: {result}{Style.RESET_ALL}")
            except Exception as e:
                print(f"Error during YouTube playback: {e}")
                speak("Sorry, I encountered an error while playing the video.")

        elif 'search on google' in query:
            try:
                speak('What do you want to search on Google, sir?')
                search_query = take_user_input().lower()
                
                if search_query == 'None' or not search_query:
                    speak("No search query provided. Please try again.")
                else:
                    speak(f'Searching Google for {search_query}. Opening your default browser.')
                    search_on_google(search_query)
                    print(f"\n{Fore.LIGHTGREEN_EX}{Back.BLACK}✓ Google search opened for: {search_query}{Style.RESET_ALL}\n")
            except Exception as e:
                print(f"Error during Google search: {e}")
                speak("Sorry, I encountered an error while searching Google.")

        elif "send whatsapp message" in query:
            speak(
                'On what number should I send the message sir? Please enter in the console: ')
            number = input("Enter the number: ")
            speak("What is the message sir?")
            message = take_user_input().lower()
            send_whatsapp_message(number, message)
            speak("I've sent the message sir.")

        elif "send an email" in query:
            speak("On what email address do I send sir? Please enter in the console: ")
            receiver_address = input("Enter email address: ")
            speak("What should be the subject sir?")
            subject = take_user_input().capitalize()
            speak("What is the message sir?")
            message = take_user_input().capitalize()
            if send_email(receiver_address, subject, message):
                speak("I've sent the email sir.")
            else:
                speak("Something went wrong while I was sending the mail. Please check the error logs sir.")

        elif 'joke' in query:
            speak(f"Hope you like this one sir")
            joke = get_random_joke()
            speak(joke)
            speak("For your convenience, I am printing it on the screen sir.")
            print(f"\n{Fore.MAGENTA}{Back.BLACK}╔═══════════════════════════════════════╗{Style.RESET_ALL}")
            print(f"{Fore.MAGENTA}{Back.BLACK}║          JOKE OF THE DAY              ║{Style.RESET_ALL}")
            print(f"{Fore.MAGENTA}{Back.BLACK}╚═══════════════════════════════════════╝{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}{joke}{Style.RESET_ALL}\n")

        elif "advice" in query:
            speak(f"Here's an advice for you, sir")
            advice = get_random_advice()
            speak(advice)
            speak("For your convenience, I am printing it on the screen sir.")
            print(f"\n{Fore.GREEN}{Back.BLACK}╔═══════════════════════════════════════╗{Style.RESET_ALL}")
            print(f"{Fore.GREEN}{Back.BLACK}║         ADVICE FOR YOU                ║{Style.RESET_ALL}")
            print(f"{Fore.GREEN}{Back.BLACK}╚═══════════════════════════════════════╝{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{advice}{Style.RESET_ALL}\n")

        elif "trending movies" in query:
            speak(f"Some of the trending movies are: {get_trending_movies()}")
            speak("For your convenience, I am printing it on the screen sir.")
            movies = get_trending_movies()
            print(f"\n{Fore.RED}{Back.BLACK}═══════════════════════════════════════{Style.RESET_ALL}")
            print(f"{Fore.RED}{Back.BLACK}🎬 Trending Movies 🎬{Style.RESET_ALL}")
            print(f"{Fore.RED}{Back.BLACK}═══════════════════════════════════════{Style.RESET_ALL}")
            for i, movie in enumerate(movies, 1):
                print(f"{Fore.MAGENTA}{i}. {movie}{Style.RESET_ALL}")
            print(f"{Fore.RED}{Back.BLACK}═══════════════════════════════════════{Style.RESET_ALL}\n")

        elif 'news' in query:
            try:
                speak("Fetching the latest news headlines for you, sir")
                news_list = get_latest_news()
                
                if not news_list or news_list == ["No articles found"]:
                    speak("Sorry, I could not fetch news headlines at this time. Please check your internet connection or try again later.")
                    print(f"{Fore.RED}News: Unable to fetch headlines{Style.RESET_ALL}")
                else:
                    # Speak each headline
                    for i, headline in enumerate(news_list, 1):
                        speak(f"Headline {i}: {headline}")
                    
                    speak("For your convenience, I am printing it on the screen sir.")
                    print(f"\n{Fore.CYAN}{Back.BLACK}═══════════════════════════════════════{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}{Back.BLACK}Latest News Headlines{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}{Back.BLACK}═══════════════════════════════════════{Style.RESET_ALL}")
                    for i, headline in enumerate(news_list, 1):
                        print(f"{Fore.BLUE}{i}. {headline}{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}{Back.BLACK}═══════════════════════════════════════{Style.RESET_ALL}\n")
            except Exception as e:
                print(f"Error getting news: {e}")
                speak("Sorry, I encountered an error while fetching news.")

        elif 'weather' in query:
            try:
                ip_address = find_my_ip()
                city_response = requests.get(f"https://ipapi.co/{ip_address}/city/", timeout=5)
                
                city_text = city_response.text.strip()
                
                # Check if the response is an error message (contains 'error' or 'RateLimited')
                if 'error' in city_text.lower() or 'ratelimited' in city_text.lower():
                    speak("Unable to determine your city due to API rate limiting. Please try again later.")
                    city = None
                elif city_response.status_code != 200:
                    speak(f"Unable to determine your city. API returned status {city_response.status_code}.")
                    city = None
                else:
                    city = city_text
                
                if city:
                    speak(f"Getting weather report for your city {city}")
                    weather, temperature, feels_like = get_weather_report(city)
                    speak(f"The current temperature is {temperature}, but it feels like {feels_like}")
                    speak(f"Also, the weather report talks about {weather}")
                    speak("For your convenience, I am printing it on the screen sir.")
                    print(f"\n{Fore.CYAN}{Back.BLACK}═══════════════════════════════════════{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}{Back.BLACK}⛅ Weather Report for {city} ⛅{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}{Back.BLACK}═══════════════════════════════════════{Style.RESET_ALL}")
                    print(f"{Fore.YELLOW}Description: {weather}{Style.RESET_ALL}")
                    print(f"{Fore.LIGHTBLUE_EX}Temperature: {temperature}{Style.RESET_ALL}")
                    print(f"{Fore.LIGHTBLUE_EX}Feels Like: {feels_like}{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}{Back.BLACK}═══════════════════════════════════════{Style.RESET_ALL}\n")
            except Exception as e:
                print(f"Error getting weather: {e}")
                speak("Sorry, I encountered an error while fetching weather data.")
