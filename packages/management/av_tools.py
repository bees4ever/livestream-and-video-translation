from pathlib import Path
from time import sleep
from os import mkdir, path
import shutil
from pathlib import Path
from datetime import datetime, timedelta
import os
import re
import json
import sys
import srt
import tempfile
import zipfile
from typing import List, Set
import itertools
import subprocess
import math
from shlex import quote
import math
from os.path import dirname
from config import (
    RTMP_URL_OUTPUT,
    PROCESSING_A_DIR,
    SOURCE_LANG,
    TARGET_LANGUAGE,
    PROCESSING_B_TMP,
    PROCESSING_B_TANSLATED,
)
import time
from translation import translate_subtitles
import logging


def get_duration_of_media_file(path_to_file: Path):
    command = f"ffprobe -i {quote(str(path_to_file))} -show_entries format=duration -v quiet -of csv='p=0'"
    result = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE).stdout.read()
    duration = float(result)
    return duration


def ffmpeg_burn_srt_mp4(mp4_file: Path, srt_file: Path, output: Path):
    command = f"ffmpeg -y -i {quote(str(mp4_file))}  -vf subtitles={quote(str(srt_file))} -c:v libx264 -c:a copy -vb 5000k {quote(str(output))}"
    result = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE).stdout.read()
    print(result)


def get_ffmpeg_speed_filter(factor: float):
    factors = _ffmpeg_atempo_factors(factor)
    return ",".join(map(lambda x: f"atempo={x}", factors))


def _ffmpeg_atempo_factors(factor: float) -> List[float]:
    if factor >= 0.5 and factor <= 2:
        return [factor]
    if factor < 1:
        base = 0.5
    else:
        base = 2
    x = math.log(factor, base)
    times = int(x)
    adaption = base ** (x - times)

    return [base] * times + [adaption]


def run_ffmpeg_speed_factor(input: Path, output: Path, factor):
    command = f"ffmpeg  -i {quote(str(input))} -y -ar 48000 -filter:a  {quote(get_ffmpeg_speed_filter(factor))} {quote(str(output))}"
    result = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE).stdout.read()


def create_file_list(chunk_files, file_list_path="file_list.txt"):
    with open(file_list_path, "w") as f:
        for file in chunk_files:
            f.write(f"file '{os.path.abspath(file)}'\n")


def remove_chunks(chunk_files):
    for file in chunk_files:
        if os.path.exists(file):
            os.remove(file)


def stream_chunks(file_list_path="file_list.txt"):

    ffmpeg_cmd = [
        "ffmpeg",
        "-re",
        "-y",
        # '-vb', '5000k',
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        file_list_path,
        "-c",
        "copy",
        "-f",
        "flv",
        RTMP_URL_OUTPUT,
    ]
    subprocess.run(ffmpeg_cmd)


# def send_audios_of_A_to_queue():
def get_top_audio_file():
    all_chunks = sorted(
        [
            os.path.join(PROCESSING_A_DIR, f)
            for f in os.listdir(PROCESSING_A_DIR)
            if f.endswith(".mp4")
        ]
    )
    if len(all_chunks) > 0:
        f_name = all_chunks[0]
        print(f_name)
        return Path(f_name)
    return None


def process_audio(model):
    f_name = get_top_audio_file()
    if f_name is None:
        time.sleep(1)
        return

    result = model.transcribe(str(f_name), language=SOURCE_LANG)
    segments = result["segments"]
    print("transcript", segments)
    if len(segments) == 0:
        segments.append(dict(start=0, end=1, text=""))
    # whisper_result_to_subtitles
    subtitles_original = []
    for i, segment in enumerate(segments):
        subtitles_original.append(
            srt.Subtitle(
                index=i,
                start=timedelta(seconds=segment["start"]),
                end=timedelta(seconds=segment["end"]),
                content=segment["text"],
            )
        )

    subtitles_original_translated = translate_subtitles(
        subtitles_original, SOURCE_LANG, TARGET_LANGUAGE
    )
    print(srt.compose(subtitles_original_translated))

    # translate_srt
    srt_path = PROCESSING_B_TMP / "translated_srt.srt"
    with open(srt_path, "w") as fp:
        fp.write(srt.compose(subtitles_original_translated))

    video_srt_out = PROCESSING_B_TANSLATED / f"{f_name.stem}_sub.mp4"
    ffmpeg_burn_srt_mp4(f_name, srt_path, video_srt_out)
    if os.path.exists(f_name):
        os.remove(f_name)


def write_text_file(path: Path, content: srt):
    with open(path, "w") as fp:
        fp.write(content)

def read_text_file(path: Path):
    with open(path, "r") as fp:
        return fp.read()