# Copyright (c) cyberyurei2000 2026
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

import yaml
from pathlib import Path


class Opt():
    def __init__(self):
        super(Opt, self).__init__()

        self.file_opt = Path("config.yaml")

    def generate_opt(self) -> None:
        self.placeholder = {
            "prefix_path": "~/.local/share/wine/",
            "prefixes": [
                {
                    "name": "",
                    "desc": "",
                    "dir_name": ""
                }
            ]
        }

        if not self.file_opt.exists():
            with open(self.file_opt, "w", encoding="utf-8") as f:
                yaml.safe_dump(self.placeholder, f, sort_keys=False)

    def get_path(self) -> str:
        with open(self.file_opt, "r") as f:
            self.data = yaml.load(f, Loader=yaml.FullLoader)
            return self.data["prefix_path"]
