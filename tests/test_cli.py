from src.cli import main


def test_status_watch_interrupt_exits_cleanly(monkeypatch, capsys):
    sleep_calls = 0

    def interrupt_after_first_status(_seconds):
        nonlocal sleep_calls
        sleep_calls += 1
        raise KeyboardInterrupt

    monkeypatch.setattr(main.time, "sleep", interrupt_after_first_status)

    exit_code = main.run_status(watch=True, sleep_interval=0)

    output = capsys.readouterr().out
    assert exit_code == 0
    assert sleep_calls == 1
    assert "Checking agent status..." in output
    assert "Status watch interrupted; exiting cleanly." in output
