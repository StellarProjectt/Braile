import pyaudio
import time
while(1):
    p = pyaudio.PyAudio()
    info = p.get_host_api_info_by_index(0)
    numdevices = info.get('deviceCount')
    for i in range(0,numdevices):
        dev = p.get_device_info_by_index(i)
        print('Device %d : %s' %(i,dev['name']))
    p.terminate()
    input('press enter to continue')
    #time.sleep(3)