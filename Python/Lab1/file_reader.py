import os


class ReadFileError(Exception):
    pass


class FileMissingError(ReadFileError):
    pass


class PermissionErrorFromReader(ReadFileError):
    pass


class IsDirectoryError(ReadFileError):
    pass


class DecodingError(ReadFileError):
    pass


class FileTooLargeError(ReadFileError):
    pass


class ReadError(ReadFileError):
    pass


def read_text_file(path, *, encoding="utf-8", max_size_bytes=10_000_000):
    if not os.path.exists(path):
        raise FileMissingError(f"File not found: {path}")
    if os.path.isdir(path):
        raise IsDirectoryError(f"Path is a directory: {path}")
    try:
        size = os.stat(path).st_size
        if size > max_size_bytes:
            raise FileTooLargeError(f"File too large: {path}")
    except PermissionError:
        raise PermissionErrorFromReader(f"Permission denied: {path}")

    try:
        with open(path, "r", encoding=encoding) as f:
            return f.read()
    except UnicodeDecodeError as e:
        raise DecodingError(f"Decoding error: {e}")
    except PermissionError:
        raise PermissionErrorFromReader(f"Permission denied: {path}")
    except Exception as e:
        raise ReadError(f"Unknown read error: {e}")
