import zipfile


def read_file(source: str, filename: str):
    with zipfile.ZipFile(source, "r") as zf:
        return zf.read(filename)
