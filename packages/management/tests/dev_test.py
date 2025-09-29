from subtitle import from_file
from transcription import transcribe_file, setup_whisper_model
from pathlib import Path

file= Path("./sample.srt")
srt_file = from_file(file)
print(srt_file)

## here the devs starts