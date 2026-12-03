try:
    with open("sample.txt", "r") as file:
        content = file.read()

    lines = len(content.splitlines())
    words = len(content.split())
    characters = len(content)

    print("Number of lines:", lines)
    print("Number of words:", words)
    print("Number of characters:", characters)

except FileNotFoundError:
    print("Error: sample.txt file not found!")