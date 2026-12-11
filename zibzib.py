#!/bin/python3

# zib -> Start Loop
# ZIB -> End Loop
# Zib -> Go to the left block
# ziB -> Go to the right block
# zIB -> Decrement block value
# ZIb -> Increment block value
# zIb -> Print current block

import sys

class Interpreter:

    def __init__(self, source_file=""):
        self.source_file = source_file
        self.blocks = [0] * 500
        self.pointer = 0
        self.code_pointer = 0
        self.source_code = None

    def reset(self):
        self.blocks = [0] * 500
        self.pointer = 0
        self.code_pointer = 0

    def set_source_file(self, source_file):
        self.source_file = source_file

    def read_source(self):
        try:
            if self.source_file == "":
                raise ValueError("No source file set.")
            f = open(self.source_file, 'r')
        except FileNotFoundError:
            print(f"Can't open {self.source_file}.")
        else:
            self.source_code = f.read()
            f.close()

    def update_pointer(self, value):
        self.pointer = (self.pointer + value) % 500

    def update_block(self, value):
        self.blocks[self.pointer] = (self.blocks[self.pointer] + value) % 256


    def find_loop_end(self):

        depth = 0
        for i in range(self.code_pointer, len(self.source_code)):
            if self.source_code[i] == "zib":
                depth += 1
            elif self.source_code[i] == "ZIB":
                depth -= 1
                if depth == 0:
                    return i

        raise SyntaxError("Error: Can't find loop end.")



    def interpret(self):

        self.code_pointer = 0

        while self.code_pointer < len(self.source_code):

            match self.source_code[self.code_pointer].strip():
                case "zIb":
                    char = chr(self.blocks[self.pointer])
                    print(char, end='')
                case "Zib":
                    self.update_pointer(-1)
                case "ziB":
                    self.update_pointer(1)
                case "ZIb":
                    self.update_block(1)
                case "zIB":
                    self.update_block(-1)
                case "zib":
                    loop_end = self.find_loop_end()

                    new_code = self.source_code[self.code_pointer+1:loop_end]
                    old_code = self.source_code

                    self.source_code = new_code

                    while self.blocks[self.pointer] != 0:
                            self.interpret()

                    self.source_code = old_code
                    self.code_pointer = loop_end

                case _:
                    raise SyntaxError(f"Unknown command: {self.source_code[self.code_pointer]}")

            self.code_pointer += 1

    def execute(self):

        if self.source_code == None:
            raise ValueError("Please read source file first using read_source method.")

        if type(self.source_code) == str:
            self.source_code = self.source_code.split()

        try:
            self.interpret()
        except SyntaxError as e:
            print(e)

        self.reset()

if __name__ == "__main__":

    args = sys.argv

    if len(args) < 2:
        print(f"Incorrect usage: {args[0]} command needs an argument. Please run:\n{args[0]} filename")
        exit(1)

    zib_interpreter = Interpreter("hellozib.zib")

    try:
        zib_interpreter.read_source()
    except ValueError as e:
        print(e)
        exit(1)

    try:
        zib_interpreter.execute()
    except ValueError as e:
        print(e)
        exit(1)