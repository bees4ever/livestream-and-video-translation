from nlp import NLPSpacyModel
from subtitle import from_file, whole_text_from_subtitle
from transcription import transcribe_file, setup_whisper_model
from pathlib import Path

file= Path("./sample.srt")
srt_file = from_file(file)
print(srt_file)

## here the devs starts

## idea:
# get the text and make sentences out of it. Map words to the sentences

text_all = whole_text_from_subtitle(srt_file)
nlp = NLPSpacyModel.load_by_lang_iso_code("de")
# erstes Problem mit leeren Zeilen!!!


doc = nlp(text_all)
list(doc.sents)

