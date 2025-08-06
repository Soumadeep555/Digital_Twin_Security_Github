import socket
import time
import numpy as np
import encodings
import Adafruit_DHT
from signal import signal, SIGPIPE, SIG_DFL
signal(SIGPIPE,SIG_DFL)
from urllib.request import urlopen
from pymycobot.mycobot import MyCobot
mc = MyCobot('/dev/ttyAMA0',1000000)
import RPi.GPIO as GPIO
GPIO.setwarnings(False)

HEADERSIZE = 80
host = '192.168.1.102'
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((host, 1243))
s.listen(5)
#Setup our API
myAPI = "BMP8QKBX7TIT5QUF" # *** SET YOUR API KEY HERE. WONT WORK OTHERWISE

def random_data():
	pin = 4
	INPUT_PIN1 = 20
	INPUT_PIN2 = 21
	GPIO.setmode(GPIO.BCM)
	GPIO.setup(INPUT_PIN1, GPIO.OUT)
	GPIO.setup(INPUT_PIN2, GPIO.OUT)
	sensor = Adafruit_DHT.DHT11
	humidity, temperature = Adafruit_DHT.read_retry(sensor, pin)
	
	if humidity is not None and temperature is not None:

	    Time_stamp = time.time()
	    Power_Status = mc.is_power_on()
	    Velocity = mc.get_speed()
	    Servo_Status = mc.is_all_servo_enable()
	    Gripper_Status = mc.get_gripper_mode()
	    Movement_Status = mc.get_movement_type()
	    rad = mc.get_radians()
	    coord = mc.get_coords()
	    pin_20 = GPIO.output(INPUT_PIN1,1)
	    pin_21 = GPIO.output(INPUT_PIN2,1)
	    
	    print('\n')
	    print('Timestamp: ',Time_stamp)
	    print('Power Status: ',Power_Status)
	    print('Velociy: ',Velocity)
	    print('Servo Status: ',Servo_Status)
	    print('Gripper Status: ',Gripper_Status)
	    print('Movement Status: ',Movement_Status)
	    print('Temp={0:0.1f}*C Humidity={1:0.1f}%'.format(temperature, humidity))
	    print('Angles of the Joints: ',rad)
	    print('Coordinates: ',coord)
	    print('Status of pin 20: ',pin_20)
	    print('Status of pin 21: ',pin_21)
	    
	    data = '{},{},{},{},{},{},{},{},{},{},{},{}'.format(Time_stamp,temperature,humidity,rad,coord,pin_20,pin_21,Power_Status,Velocity,Servo_Status,Gripper_Status,Movement_Status)
	    
	    try:
	             # Send data to ThingSpeak takes some time to open the connection
	             #f = urlopen(baseURL + "&field1=%s&field2=%s&field3=%s&field4=%s" % (Time_stamp, temperature, humidity, Velocity)+ "&field5=%s" % ("1"))
	             #f = urlopen(baseURL + "&field1=%s&field2=%s&field3=%s" % (temperature, humidity, Velocity)+ "&field4=%s" % ("1"))
	             f = urlopen(baseURL + "&field1=%s&field2=%s&field3=%s" % (temperature, humidity, Velocity))
	             #print (f.read())
	             f.read()
	             #print (Time_stamp + " " + temperature+ " " + humidity + " " + Velocity+ " " + "1")
	             f.close()
	             
	    except:
                 print ('Failed to connect to the server.')
             
	    return data

while True:
    # now our endpoint knows about the OTHER endpoint.
    clientsocket, address = s.accept()
    print(f"Connection from {address} has been established.")
    baseURL = 'https://api.thingspeak.com/update?api_key=%s' % myAPI
    print (baseURL)
    
    while True:
        time.sleep(3)
        msg = random_data()
        msg = f"{len(msg):<{HEADERSIZE}}"+msg
        print(msg)

        clientsocket.send(bytes(msg,"utf-8"))
