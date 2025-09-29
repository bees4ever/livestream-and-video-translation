from config import (
    ASSETS_DIR,
    SLEEP_TIME,
    PROCESSING_B_TANSLATED,
    BATCH_SIZE,
    ROOT_DIR,
    RTMP_URL_INPUT,
)
import os
import subprocess
import time
from av_tools import create_file_list, stream_chunks, remove_chunks, process_audio


def task_send_loop():
    ## TODO Better
    static_video_path = ASSETS_DIR / "standbild.flv"
    processed = set()

    while True:
        # Get sorted list of new .mp4 chunks
        all_chunks = sorted(
            [
                os.path.join(PROCESSING_B_TANSLATED, f)
                for f in os.listdir(PROCESSING_B_TANSLATED)
                if f.endswith(".mp4") and f not in processed
            ]
        )

        if len(all_chunks) >= BATCH_SIZE:
            batch = all_chunks[:BATCH_SIZE]
            for f in batch:
                processed.add(os.path.basename(f))

            create_file_list(batch)
            print(f"Streaming batch: {[os.path.basename(f) for f in batch]}")
            stream_chunks()
            remove_chunks(batch)
        else:
            create_file_list([static_video_path])
            stream_chunks()
            print("Waiting for more chunks...")
            time.sleep(SLEEP_TIME)


def task_process_audio_loop(whisper_model):
    while True:
        try:
            process_audio(whisper_model)
        except RuntimeError as e:
            # TODO print exception
            time.sleep(1)


def task_save_rtmp_chunks():
    cmd = f'export RTMP_URL="{RTMP_URL_INPUT}"; bash {ROOT_DIR /"save_chunks.sh"} '
    # print(cmd)
    # os.system(cmd)
    subprocess.run(cmd, shell=True, check=True)
