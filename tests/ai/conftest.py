"""Shared fixtures for AI behavioural evals.

These fixtures support the live, Bedrock-backed evals under tests/ai/. The evals
do not run in the default suite: every eval test is marked ``live_eval`` and the
default ``addopts`` in pyproject.toml deselects that marker.

``knowledge_for`` points the production loaders at a temporary copy of data/ with a
version-controlled test knowledge file overlaid, so an eval runs against the real
production load path without touching the committed data/knowledge/ files.
"""

from __future__ import annotations

import shutil
from collections.abc import Callable
from pathlib import Path

import pytest

from app import config_loader, knowledge_loader


@pytest.fixture
def knowledge_for(monkeypatch, tmp_path) -> Callable[[str, Path], None]:
    """Install a test knowledge file for a question on the real load path.

    Yields a function ``install(question_id, fixture_path)`` that:
      1. copies the real data directory to tmp_path/data and the fixture over
         tmp_path/data/knowledge/questions/<id>.md, the layout the loader expects
         (DATA_DIR/knowledge/questions/<id>.md),
      2. repoints ``config_loader.DATA_DIR`` at tmp_path/data; knowledge_loader
         reads it at call time, so this is sufficient,
      3. blanks ``config_loader.CONFIG_BUCKET`` so the configuration is read from
         that directory, not from S3,
      4. clears the configuration and knowledge caches so a prior read cannot leak in.

    monkeypatch reverts DATA_DIR and CONFIG_BUCKET on teardown, including on test
    failure, so the committed knowledge files are never at risk.
    """

    def install(question_id: str, fixture_path: Path) -> None:
        # Mirror the real data dir (config JSONs + knowledge) into a temp copy,
        # then overlay the test knowledge file. The services load BOTH config
        # snapshots and knowledge from DATA_DIR, so the temp dir must be a
        # complete data directory, not just a knowledge folder.
        real_data_dir = Path(config_loader._PACKAGED_DATA_DIR)
        if not real_data_dir.exists():
            real_data_dir = Path(config_loader._REPOSITORY_DATA_DIR)

        data_root = tmp_path / "data"
        shutil.copytree(real_data_dir, data_root, dirs_exist_ok=True)

        knowledge_dir = data_root / "knowledge" / "questions"
        knowledge_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy(fixture_path, knowledge_dir / f"{question_id}.md")

        monkeypatch.setattr(config_loader, "DATA_DIR", data_root)
        monkeypatch.setattr(config_loader, "CONFIG_BUCKET", "")
        # Config snapshot and knowledge are both cached; clear both so the
        # repointed DATA_DIR is actually read.
        config_loader.clear_cache()
        knowledge_loader.clear_knowledge_cache()

    yield install

    config_loader.clear_cache()
    knowledge_loader.clear_knowledge_cache()
