
import speech_recognition as sr
import paho.mqtt.client as mqtt
import pyaudio

while 1:
  input('Enter to continue')
  r = sr.Recognizer()
    #with sr.Microphone(device_index=2) as source:
  with sr.Microphone() as source:
      print('Say anything...')
      audio = r.listen(source)
      print('after say')
        
  try:
      text = r.recognize_google(audio, language='en-US')
      print('You say : ',text)
      #client.publish(topic,text)
      
  except sr.RequestError as e:
      print('Could not request from Google Speech Recognition service {0}'.format(e))
      
    