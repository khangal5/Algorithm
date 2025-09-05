def read_text_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "ERROR: FILE NOT FOUND"
    except UnicodeDecodeError:
        return "ERROR: ENCODING ISSUE"
    except Exception as e:
        return f"ERROR: {str(e)}"
