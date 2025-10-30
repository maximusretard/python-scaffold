from __future__ import annotations

import shutil
import sys
from importlib.metadata import PackageNotFoundError, version

from pydantic import ValidationError

from app.config.settings import find_env_path, get_settings
from app.utils.console import ok_fail

REQUIRED_PYTHON = (3, 12)
REQUIRED_ENV_VARS = ("APP_NAME",)

def check_python() -> bool:
    current = sys.version_info
    ok = (current.major, current.minor) >= REQUIRED_PYTHON
    status = ok_fail(ok)
    print(f"Python: {sys.version.split()[0]} (>= {REQUIRED_PYTHON[0]}.{REQUIRED_PYTHON[1]}) -> {status}")
    return ok


def check_uv() -> bool:
    path = shutil.which("uv")
    ok = path is not None
    status = ok_fail(ok)
    detail = path if path else "not found on PATH"
    print(f"uv: {detail} -> {status}")
    return ok


def check_pydantic_settings() -> bool:
    try:
        import pydantic_settings  # noqa: F401
        try:
            ver = version("pydantic-settings")
        except PackageNotFoundError:
            ver = "unknown"
        print(f"pydantic-settings: v{ver} -> {ok_fail(True)}")
        return True
    except Exception as e:
        print(f"pydantic-settings: import failed ({e!s}) -> {ok_fail(False)}")
        return False


def check_env_vars() -> bool:
    path = find_env_path()
    if path:
        print(f".env: found at {path} -> {ok_fail(True)}")
    else:
        print(".env: not found (using process environment)")

    try:
        s = get_settings()
        present = {k: ("set" if bool(getattr(s, k)) else "missing") for k in REQUIRED_ENV_VARS}
        print(f"env vars: {present} -> {ok_fail(True)}")
        return True
    except ValidationError as e:
        missing = []
        for err in e.errors():
            loc = err.get("loc", ())
            if isinstance(loc, tuple) and loc:
                missing.append(str(loc[-1]))
            elif loc:
                missing.append(str(loc))
        if not missing:
            missing = ["unknown"]
        print(f"env vars: missing {missing} -> {ok_fail(False)}")
        return False


def main() -> int:
    checks = [
        check_python(),
        check_uv(),
        check_pydantic_settings(),
        check_env_vars(),
    ]
    all_ok = all(checks)
    print("Result:", f"All checks passed {ok_fail(True)}" if all_ok else f"Some checks failed {ok_fail(False)}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
