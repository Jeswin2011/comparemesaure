import threading
import sys,time,pyaudio,wave
import numpy as np
import matplotlib.pyplot as plt
import speech_recognition as sr
from speech_recognition import AudioData

stop_event=threading.event()

def wait_for_enter():
    input("press enter to stop")
    stop_event.set()

def record_audio(label):
    stop_event.clear()
    p=pyaudio.PyAudio()
    stream=p.open(format=pyaudio.paInt16,channels=1,rate=16000,Input=True,frames_per_buffer=1024)
    frames=[]

    print(label, "enter to stop")
    threading.Thread(target=wait_for_enter,daemon=True).start()
    print('recording',end="",flush=True)
    while not stop_event.is_set():
        frames.append(stream.read(1024,exception_on_overflow=False))
        print(".",end="",flush=True)
    print("done")
    stream.stop_stream()
    stream.close()
    width=p.get_sample_size(pyaudio.paInt16)
    p.terminate()
    return b" ".join(frames),16000,width

def analyze_audio(data,rate):
    samples=np.frombuffer(data,dtype=np.int16)
    return{
        "duration":len(samples)/rate,
        "avg_volume":np.mean(np.abs(samples)),
        "max_volume":np.max(np.abs(samples)),
        "samples":samples
    }

def transcribe(data,rate,width):
    recognizer=sr.Recognizer()
    try:
        return recognizer.recognize_google(AudioData(data,rate,width))
    except:
        print("could not understand")

def display_stats(stats,text,label):
    print("label")
    print("Duration",stats["duration"]:.2f)
    print("Avg amplitude",stats["avg_amplitude"]:.0f)
    print("Max amplitude",stats["max_amplitude"]:.0f)