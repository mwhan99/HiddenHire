from job_boards import missing_board_errors


def test_no_missing_boards_is_silent(capsys):
    assert missing_board_errors([], 29, "Ashby") == []
    assert capsys.readouterr().out == ""


def test_one_or_two_missing_boards_only_warn(capsys):
    assert missing_board_errors(["Rutter"], 30, "Ashby") == []
    assert "::warning::Skipped Rutter" in capsys.readouterr().out
    assert missing_board_errors(["A", "B"], 30, "Ashby") == []


def test_several_missing_boards_stop_the_run():
    errors = missing_board_errors(["A", "B", "C"], 30, "Ashby")
    assert len(errors) == 1
    assert "3 of 30 Ashby boards" in errors[0]


def test_every_board_missing_stops_the_run():
    # Lever has only two companies, so both missing is the whole ATS.
    assert missing_board_errors(["A", "B"], 2, "Lever")
