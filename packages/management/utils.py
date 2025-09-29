import os
from config import (
    PROCESSING_DIR,
    PROCESSING_A_DIR,
    PROCESSING_B_TANSLATED,
    PROCESSING_B_TMP,
    PROCESSING_STATIC,
)


def setup_processing_dirs():
    for name in [
        PROCESSING_DIR,
        PROCESSING_A_DIR,
        PROCESSING_B_TANSLATED,
        PROCESSING_B_TMP,
        PROCESSING_STATIC,
    ]:
        os.makedirs(name, exist_ok=True)
