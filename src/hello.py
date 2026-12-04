from pathlib import Path

file_path = Path("hello.txt")

file_path.write_text(
    "hello i am trying to build a rag pipeline application : ",
    encoding="utf-8"
)

print("file creation is successfull!")

content=file_path.read_text(encoding="utf-8")

print("file Content: ")
print(content)