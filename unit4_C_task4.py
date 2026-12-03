try:
    with open("sample.txt", "r") as f1:
        content = f1.read()

    with open("copy.txt", "w") as f2:
        f2.write(content)

    print("File copied successfully!")

except FileNotFoundError:
    print("sample.txt not found!")