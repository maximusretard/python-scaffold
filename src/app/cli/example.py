from __future__ import annotations

from pydantic import ValidationError

from app.config.settings import get_settings
from app.utils.console import (black, blue, cyan, green, magenta, ok_fail, red,
                               use_color, white, yellow)


def main() -> int:
    # Colorized welcome
    print(cyan("Welcome to the Example CLI!"))

    # Show whether color is enabled
    color_status = "enabled" if use_color() else "disabled"
    print(f"Color output is {color_status}. Toggle with NO_COLOR=1.")

    # Get settings (and handle validation errors clearly)
    try:
        settings = get_settings()
    except ValidationError as exc:
        print(red("Configuration error: missing or invalid settings"))
        # Show a short message to hint at .env usage
        print(yellow("Copy the `.env.example` file to `.env` to get started."))
        # Optionally print the original error in red
        print(red(str(exc)))
        return 1

    # Show all settings
    print(cyan("\nResolved settings:"))
    for k, v in settings.model_dump().items():
        print(f"{magenta(k)}={green(str(v))}")

    # Get a specific setting
    print(cyan("\nTo get a specific setting:"))
    print(f"Use: {magenta('get_settings().ENV_KEY')}")
    example_value = get_settings().APP_NAME
    print(f"Example: {magenta('get_settings().APP_NAME')} -> {green(example_value)}")

    # Warning message examples
    print(cyan("\nSuccess/Error messages:"))
    print(green("✅ Example success message"))
    print(red("❌ Example error message"))
    print(yellow("⚠️ Example warning message"))
    print(f"ok_fail(True) -> {ok_fail(True)}")
    print(f"ok_fail(False) -> {ok_fail(False)}")

    # Extra color examples
    print(cyan("\nExtra color examples:"))
    for color_func in (black, blue, cyan, green, magenta, red, white, yellow):
        color_name = color_func.__name__
        print(f"{color_func(color_name)}", end=' ')
    print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
