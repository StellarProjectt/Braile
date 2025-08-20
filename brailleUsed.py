import cv2
import time
import subprocess
from paho.mqtt import client as mqtt
from pynput.keyboard import Key, Controller
from gpiozero import DistanceSensor
import json
import pickle
#import gspread 
import RPi.GPIO as GPIO
import pandas as pd
#from oauth2client.service_account import ServiceAccountCredentials 
from pprint import pprint
from datetime import datetime, timedelta
import speech_recognition as sr

#from oauth2client.service_account import ServiceAccountCredentials 
from pprint import pprint

from pydub import AudioSegment
from pydub.playback import play






import requests, urllib.parse
token = 'WmBEC1CjuuOm3D6aCzpLnYMgwFHB4m2V6HZb5MsY6HG'
url = 'https://notify-api.line.me/api/notify'
HEADERS = {'Authorization': 'Bearer ' +token}




'''
scope = ["https://spreadsheets.google.com/feeds",'https://www.googleapis.com/auth/spreadsheets',\
         "https://www.googleapis.com/auth/drive.file","https://www.googleapis.com/auth/drive"] 
creds = ServiceAccountCredentials.from_json_keyfile_name("classifbinproj-0dab5aab23de.json", scope) 
client = gspread.authorize(creds) 
#print(client)
sheet = client.open("spnv").sheet1 
data =sheet.get_all_records()
'''
#ultrasonic = DistanceSensor(echo=17, trigger=4)


#broker = 'broker.hivemq.com'
broker = 'mqtt.eclipseprojects.io'
port = 1883
brTopic = 'brText'
photoTopic = "b_photos"
client_id = 'rpi_braille'


'''
ulLev  = DistanceSensor(echo=27, trigger=22)
#ulPos  = DistanceSensor(echo=5, trigger=6)
ulTray = DistanceSensor(echo=13, trigger=26) #13 26


in3 = 12
in4 = 16
in1 = 20
in2 = 21



GPIO.setmode(GPIO.BCM)
GPIO.setup(in1,GPIO.OUT)
GPIO.setup(in2,GPIO.OUT)
GPIO.setup(in3,GPIO.OUT)
GPIO.setup(in4,GPIO.OUT)


GPIO.output(in1,GPIO.LOW)
GPIO.output(in2,GPIO.LOW)
GPIO.output(in3,GPIO.LOW)
GPIO.output(in4,GPIO.LOW)


LIMIT_SWITCH_POS0 = 25
LIMIT_SWITCH_POS1 = 8
LIMIT_SWITCH_POS2 = 7
LIMIT_SWITCH_POS3 = 1
LIMIT_SWITCH_UP = 23
LIMIT_SWITCH_DOWN = 24
limit_sw_pos=[LIMIT_SWITCH_POS0,LIMIT_SWITCH_POS1,LIMIT_SWITCH_POS2,LIMIT_SWITCH_POS3]

GPIO.setmode(GPIO.BCM)
GPIO.setup(LIMIT_SWITCH_POS0, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(LIMIT_SWITCH_POS1, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(LIMIT_SWITCH_POS2, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(LIMIT_SWITCH_POS3, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(LIMIT_SWITCH_UP, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(LIMIT_SWITCH_DOWN, GPIO.IN, pull_up_down=GPIO.PUD_UP)


scope = ["https://spreadsheets.google.com/feeds",'https://www.googleapis.com/auth/spreadsheets',\
         "https://www.googleapis.com/auth/drive.file","https://www.googleapis.com/auth/drive"] 
creds = ServiceAccountCredentials.from_json_keyfile_name("classifbinproj-0dab5aab23de.json", scope) 
client = gspread.authorize(creds)
'''

def playWave(fileName):
    wave_obj = sa.WaveObject.from_wave_file(fileName)
    play_obj = wave_obj.play()

def getTime():
    x = datetime.now()
    cTime = datetime(int(x.strftime('%Y')), \
                           int(x.strftime('%m')), \
                           int(x.strftime('%d')), \
                           int(x.strftime('%H')), \
                           int(x.strftime('%M')), \
                           int(x.strftime('%S')))
    return(cTime)

def on_connect(client, userdata, flags, reason_code):
    if reason_code == 0:
        # success connect
        print("Successfully connected to MQTT broker")
        
        client.subscribe(brTopic, qos=1)
        print("Successfully subcribe to : ",brTopic)        
        client.subscribe(photoTopic, qos=1)
        print("Successfully subcribe to : ",photoTopic) 
    if reason_code > 0:
        # error processing
        print("Failed to connect, return code %d", rc)

def on_subscribe(client, userdata, mid, reason_codes, properties):
    for sub_result in reason_codes:
        if sub_result == 1:
            # process QoS == 1
            print("Successfully subcribe to : ",topic)
        # Any reason code >= 128 is a failure.
        if sub_result >= 128:
           print("unsuccessfully subcribe to : ",topic)
            # error processing

def on_publish(client, userdata, mid):
    pass        
        
def on_message(client, userdata, msg):
    #print(msg.topic+" "+str(msg.payload))
    if msg.topic == 'photos' :
        pass
    elif msg.topic == 'resp' :
        byte_data = msg.payload.decode('utf-8')     
        dict_data = json.loads(byte_data)     
        print('Chat : ',dict_data)        
        


def playWav(category):
  song = AudioSegment.from_wav('sound/'+category+'.wav')
  play(song)

#mqttc = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1)
mqttc = mqtt.Client()
mqttc.CallbackVersion = 2
mqttc.connect("mqtt.eclipseprojects.io", 1883)
mqttc.on_connect = on_connect
mqttc.on_message = on_message
mqttc.connect(broker,port,60)
mqttc.on_publish = on_publish
mqttc.on_subscripe = on_subscribe
mqttc.loop_start()
#mqttc.loop_forever()

time.sleep(3)
keyboard= Controller()

finish = True
while(True):
    
    mode = int(input('Enter mode number(0=>voice, 1=>photo) : '))    
    if mode == 0:
      r = sr.Recognizer()
      with sr.Microphone(device_index=2) as source:
        print('Say anything...')
        audio = r.listen(source)
      try:
        text = r.recognize_google(audio, language='en-US')
        print('You say : ',text)
        mqttc.publish(brTopic,text)      
      except sr.RequestError as e:
        print('Could not request from Google Speech Recognition service {0}'.format(e))
        
    elif mode == 1:        
     input('Enter to capture image')
     cap = cv2.VideoCapture(0)
     time.sleep(2) # Wait for the camera to adjust
     ret, frame = cap.read()
     if ret:
        cv2.imwrite("image_saved.jpg", frame)
        print("Image captured successfully!")
        
        with open("image_saved.jpg",'rb') as file:
          filecontent = file.read()
          byteArr = bytearray(filecontent)
          result = mqttc.publish(photoTopic,byteArr,2)
          msg_status = result[0]
          if msg_status == 0:
            print(f"message sent to topic {photoTopic}")
          else:
            print(f"Failed to send message to topic {photoTopic}")

     else:
        print("Failed to capture image.")        
     cap.release()
      
    time.sleep(0.5)     
    
