#!/usr/bin/env python3
"""Microsoft Forms Auto Filler — command line entry point."""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from surveyfill.cli import main  # noqa: E402

BANNER = r"""
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                 MICROSOFT FORMS AUTO FILLER v2.0                   ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

 █████╗ ██████╗  █████╗ ███╗   ███╗      ███████╗███████╗
██╔══██╗██╔══██╗██╔══██╗████╗ ████║      ╚══███╔╝██╔════╝
███████║██║  ██║███████║██╔████╔██║        ███╔╝ ███████╗
██╔══██║██║  ██║██╔══██║██║╚██╔╝██║       ███╔╝  ╚════██║
██║  ██║██████╔╝██║  ██║██║ ╚═╝ ██║      ███████╗███████║
╚═╝  ╚═╝╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝      ╚══════╝╚══════╝


     __  __ _                     __            __
    /  |/  (_)___________  ______/ /_____  ____/ /_
   / /|_/ / / ___/ ___/ / / / __  / __ \/ __  / /
  / /  / / / /__/ /  / /_/ / /_/ / /_/ / /_/ / /
 /_/  /_/_/\___/_/   \__,_/\__,_/\____/\__,_/_/

                Forms Automation Suite
                   by Adam-ZS
"""


if __name__ == "__main__":
    raise SystemExit(main(banner=BANNER, app="Microsoft Forms · Auto Filler 2.0"))
