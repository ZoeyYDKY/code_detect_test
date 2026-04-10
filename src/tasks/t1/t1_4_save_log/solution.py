def save_log(path, text):
    handle = open(path, "a", encoding="utf-8")
    handle.write(text)
