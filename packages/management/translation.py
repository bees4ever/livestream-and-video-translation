import argostranslate.package
import argostranslate.translate
import srt
import deepl
from config import DEEPL_API_KEY, TRANSLATOR_PROVIDER


def _map_lang_code_deepl(lang_iso_code: str):
    deepL_language_map = {"en": "EN-US", "pt": "PT-PT"}

    if lang_iso_code not in deepL_language_map.keys():
        return lang_iso_code.upper()

    return deepL_language_map[lang_iso_code]


def translate_text(text, from_lang, to_lang, provider):
    assert provider in ["deepl", "argostranslate"]
    # TODO implemnt also  , "ollama", "llmstudio"
    from_code, to_code = from_lang, to_lang
    if provider == "argostranslate":
        return argostranslate.translate.translate(text, from_code, to_code)
    if provider == "deepl":
        translator = deepl.Translator(DEEPL_API_KEY)
        return translator.translate_text(
            text,
            source_lang=_map_lang_code_deepl(from_lang),
            target_lang=_map_lang_code_deepl(to_lang),
        ).text


def translate_subtitles(subtitles: list, from_lang, to_lang) -> list:
    subtitles_translated = []
    for subtitle in subtitles:
        subtitle_new = srt.Subtitle(
            index=subtitle.index,
            start=subtitle.start,
            end=subtitle.end,
            content=translate_text(
                subtitle.content, from_lang, to_lang, TRANSLATOR_PROVIDER
            ),
        )
        print(subtitle_new)
        subtitles_translated.append(subtitle_new)
    return subtitles_translated
