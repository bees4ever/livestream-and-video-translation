from pathlib import Path

ROOT_DIR = Path(__file__).parent

ASSETS_DIR = ROOT_DIR / "assets"

BATCH_SIZE = 3  # how many chunks per stream segment
SLEEP_TIME = 2  # time to wait before checking for new chunks
RTMP_URL_INPUT = "rtmp://127.0.0.1:1935/live/deutsch"
RTMP_URL_OUTPUT = "rtmp://a.rtmp.youtube.com/live2/p714-fq70-38gq-dxd6-25r7"

DEEPL_API_KEY = "35414c09-1fe3-8d84-0ba3-dfe54c84a88b:fx"  # , "ea1505fd-8ac8-d460-7011-452f15c3da6f:fx", ""][1]
TRANSLATOR_PROVIDER = "argostranslate"
CHUNK_DIR = "videos_tmp_chunk_dir"

WHISPER_MODEL_NAME = "medium"  # tiny or "large-v3", "large" if you want

SOURCE_LANG = "de"
TARGET_LANGUAGE = "sv"
WHISPE_DEVICE = "cpu"

PROCESSING_DIR = ROOT_DIR / Path("processing")
PROCESSING_A_DIR = PROCESSING_DIR / "A_chunks"
PROCESSING_B_TMP = PROCESSING_DIR / "B_tmp_parts"
PROCESSING_B_TANSLATED = PROCESSING_DIR / "B_translated"
PROCESSING_STATIC = PROCESSING_B_TMP / "Z_static"
