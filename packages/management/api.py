import io
import tempfile
from typing import Union

# from typing_extensions import Annotated
import shutil
from fastapi import FastAPI, File, UploadFile, Query
import base64
import uuid
from pathlib import Path
from os.path import dirname
import shutil
import srt
from pydantic import BaseModel
from typing import Union
import os
from typing import List
from pathlib import Path
import re
import argostranslate
from starlette.responses import FileResponse, StreamingResponse
import tqdm
from av_tools import write_text_file

from setup import setup_local_models
from fastapi import FastAPI, File, UploadFile
from transcription import setup_whisper_model, transcribe_file
from translator import load_by_key

app = FastAPI()
whisper_model = setup_whisper_model()


class TranslationModel(BaseModel):
    text: str
    from_code: str
    to_code: str


class TranslationTextsModel(BaseModel):
    texts: List[str] = ["Welcomse to your local Translation API."]
    from_code: str = "en"
    to_code: str = "de"


SYMBOL_BR = "[br]"
CHIFFRE_LINEBREAK = "(1234321)"


def br_to_chiffre(text: str):
    """
    Simple replace [br] to chiffre
    """
    return text.replace(SYMBOL_BR, CHIFFRE_LINEBREAK)


def chiffre_to_br(text: str):
    """
    Simple replace the chiffre to [br]
    """
    return text.replace(CHIFFRE_LINEBREAK, SYMBOL_BR)

@app.get("/")
def welcome():
    return "Please open the /docs"


@app.post("/v1/setup")
def setup_argos_translate():
    return setup_local_models()


@app.get("/v1/languages")
def setup_argos_translate():
    from_to_pairs = []
    for pack in argostranslate.package.get_installed_packages():
        from_to_pairs.append(
            {
                "from_code": pack.from_code,
                "to_code": pack.to_code,
                "description": str(pack),
            }
        )
    return from_to_pairs


choices_from_code = (
    "it",
    "nb",
    "es",
    "th",
    "ms",
    "ca",
    "fi",
    "uk",
    "he",
    "pt",
    "zh",
    "ga",
    "hi",
    "el",
    "nl",
    "da",
    "bg",
    "pl",
    "sv",
    "ru",
    "eo",
    "sq",
    "sk",
    "zt",
    "sl",
    "lv",
    "de",
    "bn",
    "ja",
    "ro",
    "et",
    "en",
    "fr",
    "lt",
    "tr",
    "ur",
    "cs",
    "id",
    "ar",
    "fa",
    "ko",
    "hu",
    "tl",
    "az",
)
choices_to_code = (
    "it",
    "nb",
    "es",
    "gaa",
    "th",
    "ms",
    "ha",
    "ca",
    "uk",
    "he",
    "fi",
    "fj",
    "pt",
    "zh",
    "pon",
    "efi",
    "af",
    "hi",
    "ilo",
    "ga",
    "el",
    "hil",
    "nl",
    "nso",
    "da",
    "bg",
    "pl",
    "loz",
    "niu",
    "ee",
    "sv",
    "ru",
    "ny",
    "eo",
    "ln",
    "mt",
    "sq",
    "sk",
    "pag",
    "zt",
    "sl",
    "pap",
    "kg",
    "bn",
    "de",
    "lv",
    "gil",
    "ja",
    "ro",
    "et",
    "en",
    "ig",
    "fr",
    "ho",
    "ur",
    "is",
    "tr",
    "id",
    "lt",
    "ar",
    "cs",
    "hr",
    "lua",
    "ko",
    "fa",
    "bi",
    "hu",
    "ht",
    "tl",
    "az",
)


@app.post("/v1/languages-query")
def setup_argos_translate_query(
    text: str = Query(),
    from_code: str = Query(
        "de", enum=choices_from_code, description="Language to translate from"
    ),
    to_code: str = Query(
        "en", enum=choices_to_code, description="Language to translate to"
    ),
):
    chiffred_text = br_to_chiffre(text)
    translated_text = argostranslate.translate.translate(
        chiffred_text, from_code, to_code
    )
    return chiffre_to_br(translated_text)


@app.post("/v1/translate/text")
def translate(translation: TranslationModel):
    from_code = translation.from_code
    to_code = translation.to_code
    chiffred_text = br_to_chiffre(translation.text)
    # Translate
    translated_text = chiffre_to_br(
        argostranslate.translate.translate(chiffred_text, from_code, to_code)
    )
    print(translated_text)

    return {
        "from_code": from_code,
        "to_code": to_code,
        "translated_text": translated_text,
    }


@app.post("/v1/translate/srt")
def translate(from_lang_iso_code: str, to_lang_iso_code: str, file: UploadFile, provider="argos"):
    assert provider in ["argos", "deepl", "ollama"]
    content = file.file.read().decode("utf-8")
    subtitles = list(srt.parse(content))
    translated = []

    translator = load_by_key(provider)(from_lang_iso_code, to_lang_iso_code)

    for i, subtitle in enumerate(subtitles):
        translated_content = translator.translate(subtitle.content)
        print(translated_content)
        translated.append(
            srt.Subtitle(
                index=i + 1,
                start=subtitle.start,
                end=subtitle.end,
                content=translated_content,
            )
        )

    return StreamingResponse(srt.compose(translated), media_type="text/srt")


@app.post("/v1/translate/list")
def translate(translation: TranslationTextsModel):
    from_code = translation.from_code
    to_code = translation.to_code
    num_hypotheses = 10
    # Translate
    translator = argostranslate.translate.get_translation_from_codes(from_code, to_code)

    translatedText = []
    for text in tqdm.tqdm(translation.texts):
        translatedText.append(translator.hypotheses(text, num_hypotheses=1)[0].value)
    return {
        "from_code": from_code,
        "to_code": to_code,
        "translated_texts": translatedText,
    }



@app.post("/v1/transcribe/media")
async def transcribe_multimedia_to_subtitle(lang_iso_code: str, file: UploadFile = File(...)):
    with tempfile.TemporaryDirectory() as tmpdir:
        filename = Path(tmpdir) / file.filename
        #out_file = Path(tmpdir) / (file.filename + ".srt")
        with open(filename, "wb") as fp:
            contents = await file.read()
            fp.write(contents)
        res = transcribe_file(filename, lang_iso_code, whisper_model)
    return StreamingResponse(res, media_type="text/srt")




