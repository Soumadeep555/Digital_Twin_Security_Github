import socket
import threading
import time
import numpy as np
import pandas as pd
from pycaret.anomaly import *
from signal import signal, SIGPIPE, SIG_DFL
signal(SIGPIPE,SIG_DFL)

HEADERSIZE = 80
host = '192.168.1.102'
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((host, 1243))

def prepare_data(x):
    input_data = x.split(",")
    timestamp = float(input_data[0])
    x1 = float(input_data[1])
    y1 = float(input_data[2])
    rad = input_data[3:9]
    coord = input_data[9:15]
    pin_20 = input_data[16]
    #pin_21 = input_data[17]
    power_status = float(input_data[17])
    velocity = float(input_data[18])
    servo_status = float(input_data[19])
    gripper_status = float(input_data[20])
    movement_status = float(input_data[21])
    
    Total_Data_Received = data[:]
    print('Total Data Received: ',Total_Data_Received)
    
    print("Timestamp :",timestamp)
    print("Temperature :",x1)
    print("Humidity :",y1)
    print("Angle of Joints :",rad)
    print("Coordinates of the Joints :",coord)
    print("GPIO Status of Pin 20 and Pin 21:",pin_20)
    #print("GPIO Status of Pin 21 :",pin_21)
    print("Power Status :",power_status)
    print("Velocity :",velocity)
    print("Servo Status :",servo_status)
    print("Gripper Status :",gripper_status)
    print("Movement Status :",movement_status)
    
    #if pin_20 == 'None' or pin_20 == 'none':
        #print("GPIO Status of Pin 20 is OFF")
    #else:
        #print("GPIO Status of Pin 20 is ON")
    #if pin_21 == 'None' or pin_21 == 'none':
        #print("GPIO Status of Pin 21 is OFF")
    #else:
        #print("GPIO Status of Pin 21 is ON")
        
    default_data = [(2,2)]
    columns = ['field1','field2']
    test = pd.DataFrame(default_data,columns=columns)
    test = test.assign(field1 = x1, field2 = y1)
    return test

while True:
    full_msg = ''
    new_msg = True
    while True:
        #msg = s.recv(16)
        msg = s.recv(80)
        if new_msg:
            msglen = int(msg[:HEADERSIZE])
            new_msg = False
        
        full_msg += msg.decode("utf-8")
        
        if len(full_msg)-HEADERSIZE == msglen:
            data = full_msg[HEADERSIZE:]
            
            #Prepare the incomming streaming data to be used by the saved ML Model:
            data_streaming = prepare_data(data)
            
            #Load and use the saved ML Model from Anomaly Detection:
            saved_iforest = load_model('/home/soumadeep/DIGITAL_TWIN/ML_Model/DT_Anomaly_Detector_ML_Model')
            new_prediction = predict_model(saved_iforest, data=data_streaming)
            
            #Final Predictions:
            if new_prediction.Anomaly[0] == 1:
               print('NORMAL')
               print('\n')
               #Prepare to send command to stop the Robotic Arm Manipulator:
               
            else:
               print('ANOMALY') 
               print('\n')
            new_msg = True
            full_msg = ""
            data1 = ""
