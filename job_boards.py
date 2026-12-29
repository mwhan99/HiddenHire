"""What the collectors do when a company's job board no longer exists.

A 404 means the board was closed or moved, so retrying will not help. One
or two are skipped with a warning, so a single company cannot block the
weekly update for everyone. More than that, or every board on an ATS at
once, looks like a change on the ATS's side, so the run still stops and
saves nothing.
"""

MAX_MISSING_BOARDS = 2


def missing_board_errors(missing, attempted, ats):
    """Warn about missing boards. Return errors when there are too many.

    missing is the company names whose board returned 404, and attempted
    is how many boards were requested. The ::warning:: prefix shows the
    message on the GitHub Actions run page.
    """
    if not missing:
        return []

    names = ", ".join(missing)
    if len(missing) > MAX_MISSING_BOARDS or len(missing) == attempted:
        return [
            f"ERROR - {len(missing)} of {attempted} {ats} boards were "
            f"not found (404): {names}"
        ]

    print(
        f"::warning::Skipped {names}: {ats} board not found (404). "
        "Update ATS_Identifier, or set Active to FALSE in the Companies "
        "sheet if the board is gone."
    )
    return []
