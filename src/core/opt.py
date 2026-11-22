# Copyright (c) cyberyurei2000 2026
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

import yaml
from pathlib import Path
import os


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
                }
            ],
            "disable_case_sen": False
        }

        if not self.file_opt.exists():
            with open(self.file_opt, "w", encoding="utf-8") as f:
                yaml.safe_dump(self.placeholder, f, sort_keys=False)

    def get_config(self) -> str:
        return str(self.file_opt)

    def get_path(self, prefix: str | None = None) -> str:
        with open(self.file_opt, "r") as f:
            self.data = yaml.load(f, Loader=yaml.FullLoader)
            self.path = os.path.expanduser(self.data["prefix_path"])

            if prefix == None:
                return self.data["prefix_path"]
            else:
                return f"{self.path}{prefix}"

    def is_empty(self) -> bool:
        with open(self.file_opt, "r") as f:
            self.data = yaml.load(f, Loader=yaml.FullLoader)
            return self.data["prefixes"][0]["name"] == ""

    def not_case_sensitivity(self) -> bool:
        with open(self.file_opt, "r") as f:
            self.data = yaml.load(f, Loader=yaml.FullLoader)
            return self.data["disable_case_sen"]

    def get_prefix_name(self, n: int) -> str:
        if self.is_empty():
            return "Empty"
        else:
            with open(self.file_opt, "r") as f:
                self.data = yaml.load(f, Loader=yaml.FullLoader)
                return self.data["prefixes"][n]["name"]

    def get_prefix_desc(self, n: int) -> str:
        if self.is_empty():
            return "Add your prefixes in the configuration file"
        else:
            with open(self.file_opt, "r") as f:
                self.data = yaml.load(f, Loader=yaml.FullLoader)
                return self.data["prefixes"][n]["desc"]

    def get_prefix_len(self) -> int:
        with open(self.file_opt, "r") as f:
            self.data = yaml.load(f, Loader=yaml.FullLoader)
            return len(self.data["prefixes"])
