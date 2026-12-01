import inspect
import os


def get_input():
    inputs = []
    caller_file = inspect.stack()[1].filename
    filename = os.path.splitext(os.path.basename(caller_file))[0] + ".txt"
    with open(filename, "r") as file:
        line = file.readline()
        while line:
            inputs.append(line.strip())
            line = file.readline()
    file.close()
    return inputs
