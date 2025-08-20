import os

def speak(text):
    os.system(f'espeak "{text}"')


while True:
    text = input('Enter your text : ')
    speak(text)

