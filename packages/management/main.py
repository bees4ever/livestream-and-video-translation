### The initial entrypoint of the livestream and video translation system

# We have 4 main processes which are started in parallel to get this system running

from utils import setup_processing_dirs
from transcription import setup_whisper_model
import threading
from tasks import task_send_loop, task_process_audio_loop, task_save_rtmp_chunks
from config import ROOT_DIR, RTMP_URL_INPUT
import subprocess
import os

#### SETUP
setup_processing_dirs()
whisper_model = setup_whisper_model()

#### in background
tasks = []

# tasks.append(threading.Thread(target=task_send_loop))
tasks.append(threading.Thread(target=task_process_audio_loop, args=(whisper_model,)))
tasks.append(threading.Thread(target=task_save_rtmp_chunks))

for task in tasks:
    task.start()

print("Main thread execution ends")
