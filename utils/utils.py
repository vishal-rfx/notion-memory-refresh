import os

def read_instruction_texts(instructions_folder="instructions"):
    """
    Reads all text files from the specified instructions folder and returns a dictionary
    mapping filenames (without extension) to their contents.
    """
    instruction_texts = {}
    if not os.path.isdir(instructions_folder):
        return instruction_texts

    for filename in os.listdir(instructions_folder):
        if filename.endswith(".txt"):
            filepath = os.path.join(instructions_folder, filename)
            with open(filepath, "r", encoding="utf-8") as f:
                key = os.path.splitext(filename)[0]
                instruction_texts[key] = f.read()
    return instruction_texts

INSTRUCTIONS = read_instruction_texts()