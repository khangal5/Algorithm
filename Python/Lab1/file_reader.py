import unittest
import os

def read_text_file(path, *, encoding="utf-8"):
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")

    try:
        with open(path, "r", encoding=encoding) as f:
            return f.read()
    except UnicodeDecodeError:
        raise ValueError("Cannot decode file")
    except Exception as e:
        raise IOError(f"Unknown read error: {e}")

if __name__ == "__main__":
    
    unittest.main(module="test_file_reader", exit=False)
