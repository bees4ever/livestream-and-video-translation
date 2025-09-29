import argostranslate
import argostranslate.package
import argostranslate.translate
import os
from pathlib import Path
import re


def setup_local_models():
    from_to_pairs = list()
    for pack in argostranslate.package.get_installed_packages():
        from_to_pairs.append((pack.from_code, pack.to_code))

    def add_package_local_path(main_path: Path):
        models = os.listdir(main_path)
        for model in models:
            print(model)
            full_path = main_path / model
            matches = re.match("translate\-(\w\w\w?)_(\w\w\w?)", model)
            print(matches)
            if matches is not None:
                pair = (matches[1], matches[2])
                if pair not in from_to_pairs:
                    # we need to load it
                    argostranslate.package.install_from_path(full_path)

    add_package_local_path(Path("/app/models/argos"))
    add_package_local_path(Path("/app/models/opus"))
    add_package_local_path(Path("/app/models/self-trained"))
    return {"success": True}
