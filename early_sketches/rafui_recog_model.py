import pytorch
import torch.nn as nn
from rafui basic print import DataReader
from rafui idle write import IdleCalibration



class RecognitionModel(nn.Module):
    pass

    
def train(model, data):
    pass

def evaluate(model, data):
    pass

def main():
    data_reader = DataReader()
    idle_calibration = IdleCalibration()
    model = RecognitionModel()
    output = model(data_reader.data)
    print(output)