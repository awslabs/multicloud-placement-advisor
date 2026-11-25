"""scripts/check_config.py checks data/ with the rules the app applies when it loads the configuration."""

import importlib.util
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _script(tmp_path):
    spec = importlib.util.spec_from_file_location("check_config", ROOT / "scripts" / "check_config.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    (tmp_path / "data").mkdir()
    for path in (ROOT / "data").glob("*.json"):
        shutil.copy(path, tmp_path / "data" / path.name)
    module.ROOT = tmp_path
    return module


def test_the_shipped_configuration_is_valid(tmp_path, capsys):
    assert _script(tmp_path).main() == 0
    assert "Configuration is valid" in capsys.readouterr().out


def test_a_broken_rule_names_the_file_and_the_rule(tmp_path, capsys):
    module = _script(tmp_path)
    path = tmp_path / "data" / "model_config.json"
    document = json.loads(path.read_text())
    document["gravity"]["firm_lead_threshold"] = 1.5
    path.write_text(json.dumps(document))
    assert module.main() == 1
    out = capsys.readouterr().out
    assert "invalid model_config.json" in out and "firm_lead_threshold" in out


def test_invalid_json_and_a_bad_provider_name_the_file(tmp_path, capsys):
    module = _script(tmp_path)
    (tmp_path / "data" / "synergies.json").write_text("{bad")
    assert module.main() == 1
    assert "data/synergies.json is not valid JSON" in capsys.readouterr().out
    second = tmp_path / "second"
    second.mkdir()
    module = _script(second)
    providers = second / "data" / "providers.json"
    document = json.loads(providers.read_text())
    document["providers"][0]["id"] = "AWS"
    providers.write_text(json.dumps(document))
    assert module.main() == 1
    assert "invalid providers.json" in capsys.readouterr().out
