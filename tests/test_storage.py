from backend.app import storage

def test_message_persists_in_order(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "DATA_DIR", tmp_path)
    monkeypatch.setattr(storage, "DB_PATH", tmp_path / "test.sqlite3")
    storage.init_db()
    storage.add_message("user", "Olá")
    storage.add_message("assistant", "Olá, senhor.")
    history = storage.get_history()
    assert [m["role"] for m in history] == ["user", "assistant"]
    assert history[1]["content"] == "Olá, senhor."

def test_clear_history(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "DATA_DIR", tmp_path)
    monkeypatch.setattr(storage, "DB_PATH", tmp_path / "test.sqlite3")
    storage.init_db()
    storage.add_message("user", "Teste")
    storage.clear_history()
    assert storage.get_history() == []
