"""Check the configuration files in data/ with the same rules the app applies when it loads them.

Run from the repository root:  python3 scripts/check_config.py
Prints "Configuration is valid" and exits 0, or prints the file and rule that failed and exits 1.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "src"), str(ROOT / "app" / "backend")]

from app.config_loader import CONFIG_FILES  # noqa: E402
from app.config_validation import ConfigValidationError, ProvidersDocument, validate_config_bundle  # noqa: E402


def _load(name: str):
    """Return one data/ file as JSON; raise ValueError naming the file when it is not valid JSON."""
    try:
        return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"data/{name} is not valid JSON: {exc}") from None


def main() -> int:
    """Validate the seven configuration files and providers.json in data/; return the exit code."""
    try:
        configs = {name: _load(name) for name in CONFIG_FILES}
        validate_config_bundle(configs)
        try:
            ProvidersDocument.model_validate(_load("providers.json"))
        except ValueError as exc:
            raise ConfigValidationError("invalid providers.json") from exc
    except (ConfigValidationError, ValueError) as exc:
        print(exc)
        if exc.__cause__:
            print(exc.__cause__)
        return 1
    print("Configuration is valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
