from pathlib import Path


def read_config(path):
    with open(path) as handle:
        return handle.read()
