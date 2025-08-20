import cv2
import time
import subprocess
from paho.mqtt import client as mqtt
from pynput.keyboard import Key, Controller
from gpiozero import DistanceSensor
import json
import pickle
#import gspread 
import RPi.GPIO as gpio
import pandas as pd
#from oauth2client.service_account import ServiceAccountCredentials 
from pprint import pprint
from datetime import datetime, timedelta
import os




#from oauth2client.service_account import ServiceAccountCredentials 
from pprint import pprint

from pydub import AudioSegment
from pydub.playback import play

import speech_recognition as sr
import pyaudio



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
#topic = "b_photos"
#brText_topic = 'brText'
client_id = 'rpi_braille'

cImage_topic  = 'cImage_topic'
ttos_topic    = 'ttos_topic'
chText_topic  = 'chText_topic'
ttob_topic    = 'ttob_topic'
mText_topic   = 'mText_topic'
sText_topic   = 'sText_topic'
sWord_topic   = 'sWord_topic'
resetMode_topic = 'resetMode_topic'
resetText_topic = 'resetText_topic'
bMode1 = 12
bMode2 = 16
bMode3 = 20
bMode4 = 21

gpio.setmode(gpio.BCM)
gpio.setup(bMode1,gpio.IN)
gpio.setup(bMode2,gpio.IN)
gpio.setup(bMode3,gpio.IN)
gpio.setup(bMode4,gpio.IN)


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

def forward():
         GPIO.output(in1,GPIO.HIGH)
         GPIO.output(in2,GPIO.LOW)
         print("forward")
         
def stop():
        print("stop")
        GPIO.output(in1,GPIO.LOW)
        GPIO.output(in2,GPIO.LOW)

def backward():
        print("backward")        
        GPIO.output(in1,GPIO.LOW)
        GPIO.output(in2,GPIO.HIGH)

def incPosition(num):
    forward()
    time.sleep(0.5)
    a=GPIO.input(limit_sw_pos[num])
    print('sw pos[{}]:{}'.format(num,a))
    while a == 0:
        a=GPIO.input(limit_sw_pos[num])
        print('sw pos[{}]:{}'.format(num,a))
    stop()
    
def decPosition(num):
    backward()
    time.sleep(0.5)
    a=GPIO.input(limit_sw_pos[num])
    print('sw pos[{}] {}:'.format(num,a))
    while a == 0:
        a=GPIO.input(limit_sw_pos[num])
        print('sw pos[{}]:{}'.format(num,a))
    stop()
'''    
#def on_connect(client, userdata, flags, reason_code, properties):


def speak(text):
    #os.system(f'espeak "{text}"')
    subprocess.run(["espeak",text])
    return 

'''
cImage_topic = 'cImage_topic'
ttos_topic   = 'ttos_topic'
chText_topic = 'chText_topic'
ttob_topic   = 'ttov_topic'
mText_topic  = 'mText_topic'
'''
def on_connect(client, userdata, flags, reason_code):
    if reason_code == 0:
        # success connect
        print("Successfully connected to MQTT broker")
        
        client.subscribe(cImage_topic, qos=1)
        print("Successfully subcribe to : ",cImage_topic)
        client.subscribe(ttos_topic, qos=1)
        print("Successfully subcribe to : ",ttos_topic)
        client.subscribe(chText_topic, qos=1)
        print("Successfully subcribe to : ",chText_topic)
        client.subscribe(ttob_topic, qos=1)
        print("Successfully subcribe to : ",ttob_topic)
        client.subscribe(mText_topic, qos=1)
        print("Successfully subcribe to : ",mText_topic)
        client.subscribe(sText_topic, qos=1)
        print("Successfully subcribe to : ",sText_topic)
        client.subscribe(sWord_topic, qos=1)
        print("Successfully subcribe to : ",sWord_topic)
        client.subscribe(resetText_topic, qos=1)
        print("Successfully subcribe to : ",resetMode_topic)
        
        #client.subscripb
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

#def on_publish(client):
def on_publish(client):
     with open("image_saved.jpg",'rb') as file:
        filecontent = file.read()
        byteArr = bytearray(filecontent)
        #print(byteArr)
        result = client.publish(cImage_topic,byteArr,2)
        #result = client.publish(topic1,'hello')
     msg_status = result[0]
     if msg_status == 0:
        print(f"message sent to topic {cImage_topic}")
     else:
        print(f"Failed to send message to topic {cImage_topic}")


def imageMode(client):
    speak('You work in image mode')
    cap = cv2.VideoCapture(0)
    time.sleep(2) # Wait for the camera to adjust
    ret, frame = cap.read()
    
    if ret:
        cv2.imwrite("image_saved.jpg", frame)
        print("Image captured successfully!")
        on_publish(mqttc) 
    else:
        print("Failed to capture image.")        
    cap.release()
    #speak('Please select mode')

def voiceMode(client):
 speak('You work in voice mode')
 r = sr.Recognizer()
 flag = 1
 while flag:
  #print(sr.Microphone.list_microphone_names())
  #time.sleep(60)
  
  #with sr.Microphone(device_index=3) as source:
  with sr.Microphone() as source:
      print('Say anything...')
      speak('Please say anything')
      audio = r.listen(source)
   
  try:
      text = r.recognize_google(audio, language='en-US')
      #text = r.recognize_google(audio, language='th')
      print('You say : ',text)
      mqttc.publish(ttob_topic,text)
      t_split = text.split()
      print('Size of Message : ',len(t_split))
      

      '''
      for i in t_split:
        f_sent = 1
        print(i) 
        if i != '\n' or '*' or ' ' or '?':
          speak(i)
          #client.publish(,i)
            
          time.sleep(1)      
      #client.publish(chText_topic,text)
      '''
      flag = 0
      #speak('Please select mode')     
  except sr.UnknownValueError:
      #print('Could not request from Google Speech Recognition service {0}'.format(e))
      speak('UnKnowValue, Please Say anything again') 
  except sr.RequestError as e:
      print('Could not request from Google Speech Recognition service {0}'.format(e))
  '''
  except KeyboardInterrupt:
      speak('keyboard is interrupted')
      speak('please select mode')
  '''    
      
    
def chatMode(client):
 speak('You work in chat mode')
 r = sr.Recognizer()
 flag = 1
 while flag: 
  with sr.Microphone() as source:
      print('Say anything...')
      speak('Please say anything')
      audio = r.listen(source)
    
  try:
      text = r.recognize_google(audio, language='en-US')
      print('You say : ',text)
      client.publish(chText_topic,text)
      flag = 0
      
  except sr.UnknownValueError:
      #print('Could not request from Google Speech Recognition service {0}'.format(e))
      speak('UnKnowValue, Please Say anything again') 
  except sr.RequestError as e:
      print('Could not request from Google Speech Recognition service {0}'.format(e))  
  #speak('please select mode') 

def resetMode(client):
 speak('You work in reset mode')
 client.publish(resetMode_topic,0)
 


'''
def chkBin(bin):
  sheet = client.open("spnv").sheet1 
  data =sheet.get_all_records()
  df = pd.DataFrame(data)
  if bin=='plastic':
      df_plastic_bin = df.loc[df['material']=='plastic']
      df_plastic_bin_tail=df_plastic_bin.tail(1)
      print('tail ; ',df_plastic_bin_tail)
      level = df_plastic_bin_tail.get(key='level')
      #print(type(level))
      print('level of plastic bin : ',level)
      if float(level.item()) >= 50.0 :
          rLevel = 'full'
          print('Plastic Bin is Full')
      else:
          rLevel = 'can drop'
          print('Plastic Bin can drop')
      return rLevel
      
  elif bin=='aluminium':
      df_aluminium_bin = df.loc[df['material']=='aluminium']
      df_aluminium_bin_tail=df_aluminium_bin.tail(1)
      level = df_aluminium_bin_tail.get(key='level')
      print('level of aluminium bin : ',level)
      if float(level.item()) >= 50.0 :
          rLevel = 'full'
          print('Aluminium Bin is Full')
      else:
          rLevel = 'can drop'
          print('Aluminium Bin can drop')
      return rLevel

  elif bin=='glass':
      df_glass_bin = df.loc[df['material']=='glass']
      df_glass_bin_tail=df_glass_bin.tail(1)
      level = df_glass_bin_tail.get(key='level')
      print('level of glass bin : ',level)
      if float(level.item()) >= 50.0 :
          rLevel = 'full'
          print('Glass Bin is Full')
      else:
          rLevel = 'can drop'
          print('Glass Bin can drop')
      return rLevel
    
  elif bin=='any':
      df_any_bin = df.loc[df['material']=='any']
      df_any_bin_tail=df_any_bin.tail(1)
      level = df_any_bin_tail.get(key='level')
      print('level of any bin : ',level)
      if float(level.item()) >= 50.0 :
          rLevel = 'full'
          print('Any Bin is Full')
      else:
          rLevel = 'can drop'
          print('Any Bin can drop')
      return rLevel
    
'''    
def on_message(client, userdata, msg):
    #print(msg.topic+" "+str(msg.payload))
    if msg.topic == 'cImage_topic' :
        #response = msg.payload.decode('utf-8')
        response = msg.payload
        #print('type of data : ',type(byte_data))
        print('Response : ',response)
        mqttc.publish(ttob_topic,response)
        
    elif msg.topic == 'sWord_topic' :
        message = msg.payload.decode('utf-8')
        print("Topic : ",msg.topic," Message : ",message)
        speak(message)
        
    elif msg.topic == 'ttos_topic' :
        byte_data = msg.payload.decode('utf-8')
        #byte_data = msg.payload
        #print('type of data : ',type(byte_data))
        print('Chat : ',byte_data)
        t_split = byte_data.split()
        print('Size of Message : ',len(t_split))
        #client.publish(ttob_topic,byte_data)
        #client.publish('ttob_topic','ttob topic')
        speak(byte_data)
        mqttc.publish(ttob_topic,byte_data)
        #speak('After this is each word')
        
        '''
        for i in t_split:
            f_sent = 1
            print(i) 
            if i != '\n' or '*' or ' ' or '?':
              speak(i)
              #client.publish(,i)
              
              time.sleep(1)
            
            
        #speak(byte_data)
        time.sleep(1)
        
        speak('please select mode')       
        '''
    
    elif msg.topic == 'ttob_topic' :
        pass
    elif msg.topic == 'mText_topic' :
        pass
    '''    
    elif msg.topic == brText_topic:
        byte_data = msg.payload.decode('utf-8')
        #print('type of data : ',type(byte_data))
        #dict_data = json.loads(byte_data)
        #print('type of dict : ',type(dict_data))
        print('Chat : ',byte_data)
        t_split = byte_data.split()
        print('Size of text : ',len(t_split))
        speak(byte_data)
        time.sleep(1)
        return
    ''' 
    

'''
def playWav(category):
  song = AudioSegment.from_wav('sound/'+category+'.wav')
  play(song)
      
def addNewRow(category,material,level):
  current = datetime.now()
  dayName = current.strftime("%A")
  ymd     = current.strftime("%Y-%m-%d")
  time    = current.strftime("%H:%M:%S")
  amount=1
  print("{:12} : {}".format("Day Name",dayName))
  print("{:12} : {}".format("Date",ymd))
  print("{:12} : {}".format("Time",time))
  print("{:12} : {}".format("Category",category))
  print("{:12} : {}".format("Material",material))
  print("{:12} : {}".format("Amount",amount))
  print("{:12} : {}".format("Bin Level",level))
  newRowData = [dayName, ymd, time,category,material,amount,level]
  sheet.append_row(newRowData)
  
def dumping():
    GPIO.output(in3,GPIO.HIGH)
    GPIO.output(in4,GPIO.LOW)
    time.sleep(0.8)
    GPIO.output(in3,GPIO.LOW)
    GPIO.output(in4,GPIO.HIGH)
    time.sleep(0.8)
    GPIO.output(in3,GPIO.LOW)
    GPIO.output(in4,GPIO.LOW)
    
    
def pBin(category,material):    
    level=chkBin('plastic')
    #level=chkBin()
    if level=='full':
      playWav('plastic')
      #playWav(material)  
      print('send message to line notify')
      msg = 'Plastic bin is full'
      reponse = requests.post(url,headers=HEADERS,params={'message':msg})
    else:    
      print('plastic bin can droped')
      incPosition(3)
      print('dumping')
      dumping()
      time.sleep(1)
      level = 70-round(ulLev.distance*100,2)
      #level=getdistanceFromUltrasoic
      decPosition(0)
      addNewRow(category,material,level)
    
    
def aBin(category,material):
    level=chkBin('aluminium')
    #level=chkBin(material)
    if level=='full':
      playWav('aluminium')
      print('send message to line notify')
      msg = 'Aluminium bin is full'
      reponse = requests.post(url,headers=HEADERS,params={'message':msg})            
    else:    
      print('Aluminium Bin can drop')
      incPosition(2)
      print('drumpping..')
      dumping()
      time.sleep(1)
      level = 70-round(ulLev.distance*100,2)
      #level=getdistanceFromUltrasoic
      decPosition(0)
      addNewRow(category,material,level)
    
    
def gBin(category,material):
    level=chkBin('glass')
    if level=='full':
      playWav('glass')
      print('send message to line notify')
      msg = 'Glass bin is full'
      reponse = requests.post(url,headers=HEADERS,params={'message':msg})
    else:    
      print('Glass Bin can drop')
      incPosition(1)
      print('drumpping..')
      dumping()
      time.sleep(1)
      level = 70-round(ulLev.distance*100,2)
      decPosition(0)
      addNewRow(category,material,level)
    
def anyBin(category,material):
    level=chkBin('any')
    if level=='full':
      playWav('any')
      print('send message to line notify')
      msg = 'Any bin is full'
      reponse = requests.post(url,headers=HEADERS,params={'message':msg})
    else:    
      print('Any Bin can drop')
      #incPosition(0)
      print('drumpping..')
      dumping()
      time.sleep(1)
      level = 70-round(ulLev.distance*100,2)
      #decPosition(0)
      addNewRow(category,material,level)
'''



#mqttc = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1)
mqttc = mqtt.Client()
mqttc.CallbackVersion = 2
mqttc.connect("mqtt.eclipseprojects.io", 1883)
mqttc.on_connect = on_connect
mqttc.on_message = on_message
mqttc.connect(broker,port,60)
#mqttc.on_publish = on_publish
#mqttc.on_subscripe = on_subscribe
mqttc.loop_start()
#mqttc.loop_forever()

time.sleep(3)
keyboard= Controller()

finish = True
t_welcome = 'Hello welcome to Breaill Project.'
t_slmode ='Please select mode'

speak(t_welcome)
speak(t_slmode)
while(True):
    mode1 = gpio.input(bMode1)
    mode2 = gpio.input(bMode2)
    mode3 = gpio.input(bMode3)
    mode4 = gpio.input(bMode4)
    print('Mode1 : ',mode1)
    print('Mode2 : ',mode2)
    print('Mode3 : ',mode3)
    print('Mode4 : ',mode4)
    print()
    time.sleep(0.5)
    
    #mode = int(input('Please select mode : '))
    if mode1 == 0:  			# Voice Mode
        voiceMode(mqttc)
    elif mode2 == 0:			# Image Mode
        imageMode(mqttc)
    elif mode3 == 0:			# Chat Mode
        chatMode(mqttc)
    elif mode4 == 0:			# Chat Mode
        resetMode(mqttc)
    
    
    
    '''
    #trayDis = round(ulTray.distance*100,2)
    #print('Tray Distance : ',trayDis,'Finish : ',finish)
    #if finish:     
    #  if trayDis < 5 :      
        command=["python","testKeyPress.py"]#,"Start-Sleep -Seconds 3","Start-Process press_s.ahk"]
        subprocess.run(command)
        time.sleep(8)
        print('Sending image to PC')
        on_publish(mqttc)
        finish = False
    '''
         
    