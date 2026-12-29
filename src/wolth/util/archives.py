"""Archive read utilities.

Thin convenience wrappers around :mod:`zipfile`.
"""

import zipfile


def read_file(source: str, filename: str) -> bytes:
    """Read a single member from a ZIP archive.

    Args:
        source: Path to the ZIP archive.
        filename: Name of the member to read inside the archive.

    Returns:
        The raw bytes of the member.

    Raises:
        FileNotFoundError: If *source* does not exist.
        zipfile.BadZipFile: If *source* is not a valid ZIP archive.
        KeyError: If *filename* is not present in the archive.
    """
    with zipfile.ZipFile(source, "r") as zf:
        return zf.read(filename)
