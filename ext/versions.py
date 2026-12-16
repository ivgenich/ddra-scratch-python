"""Release tags of the coach's plans."""

from packaging.version import InvalidVersion, parse


def newest(tags: list[str]) -> str | None:
    """The newest release tag. Tags that are not versions ("nightly") never win; None when no tag is a version."""
    valid = []
    for tag in tags:
        try:
            valid.append((parse(tag), tag))
        except InvalidVersion:
            pass
    if not valid:
        return None
    return max(valid, key=lambda p: p[0])[1]
