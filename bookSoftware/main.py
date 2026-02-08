import os, json


class Directory:
    def __init__(self, path: str, name: str):
        self.path = path
        self.name = name


class Chapter:
    def __init__(self, name: str, path: str):
        self.name = name
        self.path = path
    
    def __repr__(self):
        return f"name: {self.name}, path: {self.path}"


class Book:
    def __init__(self, title: str, author: str, version: str, chapters: list[Chapter]):
        self.title = title
        self.author = author
        self.version = version
        self.chapters = chapters
    
    def __repr__(self):
        return f"title: {self.title}, author: {self.author}, version: {self.version}, chapters: {self.chapters}"


def openFolder(path: str) -> list[Directory]:
    directories = []

    for directory in os.listdir(path):
        directoryPath = os.path.join(path, directory)
        directoryName = os.path.basename(directoryPath)

        newDirectory = Directory(directoryPath, directoryName)
        directories.append(newDirectory)
    
    return directories

def getIndexContent(path: str) -> dict:
    content = {"title": None, "author": None, "version": None}

    with open(path, "r") as file:
        data = json.load(file)
        for key, value in data.items():
            if key == "title":
                content["title"] = value
            elif key == "author":
                content["author"] = value
            elif key == "version":
                content["version"] = value
    
    return content

def getChapters(path: str) -> list[Chapter]:
    chapters = []

    for directory in openFolder(path):
        if directory.name.endswith(".txt"):
            newChapter = Chapter(directory.name.rstrip(".txt"), directory.path)
            chapters.append(newChapter)
    
    return chapters

if __name__ == "__main__":
    bookPath = r"C:\Users\karin\OneDrive\Desktop\NewBook"
    bookInfo = {"title": None, "author": None, "version": None, "chapters": []}

    for directory in openFolder(bookPath):
        if directory.name == "index.json":
            indexContent = getIndexContent(directory.path)
            
            bookInfo["title"] = indexContent["title"]
            bookInfo["author"] = indexContent["author"]
            bookInfo["version"] = indexContent["version"]
        elif directory.name == "chapters":
            chapters = getChapters(directory.path)
            for chapter in chapters:
                bookInfo["chapters"].append(chapter)
    
    newBook = Book(bookInfo["title"], bookInfo["author"], bookInfo["version"], bookInfo["chapters"])
    print(newBook)
