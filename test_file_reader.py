from file_reader import read_text_file

print("File path and content:")

while True:
    path = input("File: ")
    if path.lower() == "done":
        break

    expected_content = input("content: ")

    content = read_text_file(path)
    print(f"Content:\n{content}")

    if content.strip() == expected_content.strip():
        print("Result: PASS")
    else:
        print(f"Result: FAIL ({expected_content})")
