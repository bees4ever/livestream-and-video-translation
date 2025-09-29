### Setup a virtual ENV


`conda create -n live-translation-stream python=3.11`
`conda activate live-translation-stream`


## whisper on ARM
# Step 1: Install whisper
pip install -U openai-whisper

# Step 2: Install faster PyTorch (MPS backend = GPU on Mac)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# Step 3: Install ffmpeg (if not already)
``# brew install ffmpeg``

# Step 4: (Optional) Install coremltools if you want CoreML acceleration
pip install coremltools


# RTMP Server
docker run -d -p 1935:1935 --name nginx-rtmp tiangolo/nginx-rtmp

# https://github.com/tiangolo/nginx-rtmp-docker

# downlaod parts of livestream

```ffmpeg -i rtmp://127.0.0.1:1935/live/sample -c:v libx264 -g 15 -c:a aac -preset veryfast -segment_time 10 -reset_timestamps 1  -f segment livestream-downloaded/%03d.mp4````


### Setup Development environment

- ``python3.11 -m venv venv``
- ` . ./venv/bin/activate`
- `pip install -r requirements.txt `


### AB HIER TODO

## Start the whole pipeline

1. edit .env
1. `bash A_save_chunks.sh`




#### TODO for the rebuild in Docker


## RUN API

uvicorn api:app --reload