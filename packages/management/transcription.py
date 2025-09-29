import whisper
from config import WHISPER_MODEL_NAME, WHISPE_DEVICE
from pathlib import Path
import srt
from datetime import timedelta


def setup_whisper_model():
    model = whisper.load_model(WHISPER_MODEL_NAME)
    # Move it to the best available device
    assert WHISPE_DEVICE in ["cpu", "gpu"]
    model = model.to(WHISPE_DEVICE)
    return model


def transcribe_file(file: Path, lang_iso_code: str, model):
    result = model.transcribe(str(file), language=lang_iso_code)
    segments = result["segments"]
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

    return srt.compose(subtitles_original)
