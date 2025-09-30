from nlp import NLPSpacyModel
from subtitle import from_file, whole_text_from_subtitle
from transcription import transcribe_file, setup_whisper_model
from pathlib import Path

from translator import Argostranslate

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
list(map(lambda x: str(x), doc.sents))



translator = Argostranslate("de", "en")

translated_sents = translator.translate_list(list(map(lambda x: str(x), doc.sents)))

# TODO irgendwoe in eine func

srt_doc = nlp(srt_file.rows[2].content)