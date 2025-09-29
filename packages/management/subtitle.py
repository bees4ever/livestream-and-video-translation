from pathlib import Path
from typing import List

import srt
from srt import Subtitle

from av_tools import read_text_file


class SubtitleFile:
    def __init__(self, rows: List[Subtitle]):
        self.rows=rows


def from_file(path: Path) -> SubtitleFile:
    return SubtitleFile(list(srt.parse(read_text_file(path))))


def transform_subtitle_to_sentence(subtitles: List[Subtitle]):
    pass
