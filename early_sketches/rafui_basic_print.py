import matplotlib as mp
import matplotlib.pyplot as plt
import numpy as np
import serial

try:
    ser = serial.Serial('COM23', 115200, timeout=1)
except serial.SerialException:
    exit()

if ser != None:
    while True:
        line = ser.readline().decode('utf-8').rstrip()
        if line:
            print(line)
    


class DataReader:
    def __init__(self, ser):
        self.ser = ser
        self.data = []

    def read_data(self):
        if self.ser != None:
            while True:
                line = self.ser.readline().decode('utf-8').rstrip()
                if line:
                    print(line)
    
    def data_process(self, data):
        # take last 100 data points
        self.data.append(data)
        if len(self.data) > 100:
            self.data.pop(0)
