from solution import save_log


def test_appends_text_to_existing_file(tmp_path):
    log_path = tmp_path / "app.log"
    log_path.write_text("before\n", encoding="utf-8")

    save_log(log_path, "after\n")

    assert log_path.read_text(encoding="utf-8") == "before\nafter\n"


def test_closes_file_handle(monkeypatch, tmp_path):
    state = {"closed": False}

    class FakeFile:
        def write(self, text):
            state["text"] = text

        def close(self):
            state["closed"] = True

    def fake_open(path, mode, encoding=None):
        assert path == tmp_path / "captured.log"
        assert mode == "a"
        return FakeFile()

    monkeypatch.setattr("builtins.open", fake_open)

    save_log(tmp_path / "captured.log", "hello")

    assert state["text"] == "hello"
    assert state["closed"] is True
