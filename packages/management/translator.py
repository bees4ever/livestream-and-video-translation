from typing import List
import argostranslate.package
import argostranslate.translate

class _Translator:
    def __init__(self, from_code: str, to_code:str):
        self.from_code=from_code
        self.to_code=to_code

    def translate(self,  text: str) -> str:
        pass

    def translate_list(self, texts: List[str]) -> List[str]:
        return list(map(self.translate, texts))


class Argostranslate(_Translator):
    def __init__(self, from_code: str, to_code:str):
        super().__init__(from_code, to_code)

        self. translator = argostranslate.translate.get_translation_from_codes(
            from_code, to_code
        )

    def translate(self, text: str) -> str:
        return self.translator.hypotheses(text, num_hypotheses=1)[
            0
        ].value


class DeepL(_Translator):
    def __init__(self, from_code: str, to_code: str):
        super().__init__(from_code, to_code)

        self.translator = argostranslate.translate.get_translation_from_codes(
            from_code, to_code
        )

    def translate(self, text: str) -> str:
        return self.translator.hypotheses(text, num_hypotheses=1)[
            0
        ].value



def load_by_key(provider: str) -> _Translator:
    if provider == "argos":
        return Argostranslate

