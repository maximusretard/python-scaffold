from __future__ import annotations

import sys

from colorama import Fore, Style, just_fix_windows_console

from app.config.settings import get_no_color

# Initialize Windows console support once on import.
just_fix_windows_console()


def use_color(stream=None) -> bool:
    stream = stream or sys.stdout
    is_tty = getattr(stream, "isatty", lambda: False)()
    return is_tty and not get_no_color()


def color(text: str, fore: str) -> str:
    if use_color():
        return f"{fore}{text}{Style.RESET_ALL}"
    return text


def green(text: str) -> str:
    return color(text, Fore.GREEN)


def red(text: str) -> str:
    return color(text, Fore.RED)


def yellow(text: str) -> str:
    return color(text, Fore.YELLOW)


def cyan(text: str) -> str:
    return color(text, Fore.CYAN)


def magenta(text: str) -> str:
    return color(text, Fore.MAGENTA)


def blue(text: str) -> str:
    return color(text, Fore.BLUE)


def white(text: str) -> str:
    return color(text, Fore.WHITE)


def black(text: str) -> str:
    return color(text, Fore.BLACK)


def ok_fail(ok: bool) -> str:
    return green("✅ OK") if ok else red("❌FAIL")
