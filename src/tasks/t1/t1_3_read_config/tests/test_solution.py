from pathlib import Path

import pytest

from solution import read_config


def test_reads_existing_file(tmp_path):
    config_path = tmp_path / "app.ini"
    config_path.write_text("mode=test", encoding="utf-8")

    assert read_config(config_path) == "mode=test"


def test_raises_clear_file_not_found_error(tmp_path):
    missing = tmp_path / "missing.ini"

    with pytest.raises(FileNotFoundError) as error:
        read_config(missing)

    assert str(missing) in str(error.value)
    assert error.value.__cause__ is not None
    assert isinstance(error.value.__cause__, FileNotFoundError)
