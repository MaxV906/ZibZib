#!/bin/python3

# Instruction set:

# zib -> Start Loop
# ZIB -> End Loop
# Zib -> Go to the left block
# ziB -> Go to the right block
# zIB -> Decrement block value
# ZIb -> Increment block value
# ZiB -> Print current block
# zIb -> User Input

# Live Interpreter exclusive commands:

# ptr -> Print Pointer Position
# mmb -> Print Block Value
# rst -> Reset Memory
# rsc -> Reset Code
# pci -> Print Code Instructions
# run -> Run the program
# exit -> Exit Live Interpreter

import sys

class Code:

    def __init__(self):
        self.reset()

    def set_insturctions(self, instructions):
        if type(instructions) != str:
            raise ValueError("Instructions must be of type string.")
        self.instructions = instructions

    def get_instructions(self):
        return self.instructions

    def set_source_file(self, source_file):
        if type(source_file) != str:
            raise ValueError("Source file must be a string.")
        self.source_file = source_file

    def read_source(self):
        if self.source_file is None:
            raise ValueError("No source file set.")
        with open(self.source_file, 'r') as f:
            self.set_insturctions(f.read())

    def set_pointer(self, position):
        self.pointer = position

    def get_pointer_position(self):
        return self.pointer

    def reset(self):
        self.source_file = None
        self.instructions = None
        self.pointer = 0
class Memory:

    def __init__(self):
        self.reset()

    def reset(self):
        self.blocks = [0] * 500
        self.pointer = 0

    def get_pointer_position(self):
        return self.pointer

    def update_pointer(self, value):
        self.pointer = (self.pointer + value) % 500

    def update_block(self, value):
        self.blocks[self.pointer] = (self.blocks[self.pointer] + value) % 256

    def get_block_value(self):
        return self.blocks[self.pointer]
class Interpreter:

    def __init__(self, source_file=None, live=False):

        self.code = Code()
        self.memory = Memory()
        self.live = live

        if type(source_file) == str:
            self.code.set_source_file(source_file)

    def reset(self):
        self.code.reset()
        self.memory.reset()

    def set_source_file(self, source_file):
        try:
            self.code.set_source_file(source_file)
        except ValueError as e:
            print(e)

    def read_source(self):
        try:
            self.code.read_source()
        except ValueError as e:
            print(e)

    def update_pointer(self, value):
        self.memory.update_pointer(value)

    def update_block(self, value):
        self.memory.update_block(value)

    def find_loop_end(self):

        depth = 0
        pointer_position = self.code.get_pointer_position()
        instructions = self.code.get_instructions()

        for i in range(pointer_position, len(instructions) - 3):
            current_line = instructions[i:i+3]
            if current_line == "zib":
                depth += 1
            elif current_line == "ZIB":
                depth -= 1
                if depth == 0:
                    return i

        raise SyntaxError("Error: Can't find loop end.")

    def interpret(self):

        self.code.set_pointer(0)
        instructions = self.code.get_instructions()

        while self.code.pointer < len(instructions) - 3:

            pointer_position = self.code.get_pointer_position()
            current_line = instructions[pointer_position:pointer_position + 3]

            match current_line:
                case "ZiB":
                    char = chr(self.memory.blocks[self.memory.get_pointer_position()])
                    print(char, end='')
                case "zIb":
                    user_input = input("INPUT> ")
                    if user_input.isdigit():
                        self.memory.update_block(int(user_input.strip()))
                    else:
                        for c in user_input:
                            self.memory.update_block(ord(c))
                            self.update_pointer(1)
                        self.update_pointer(len(user_input) * -1)
                case "Zib":
                    self.memory.update_pointer(-1)
                case "ziB":
                    self.memory.update_pointer(1)
                case "ZIb":
                    self.memory.update_block(1)
                case "zIB":
                    self.memory.update_block(-1)
                case "zib":
                    loop_end = self.find_loop_end()

                    new_instructions = self.code.instructions[pointer_position+1:loop_end]
                    old_instructions = self.code.get_instructions()

                    self.code.set_insturctions(new_instructions)

                    while self.memory.blocks[self.memory.get_pointer_position()] != 0:
                            self.interpret()

                    self.code.set_insturctions(old_instructions)
                    self.code.set_pointer(loop_end)

            self.code.pointer += 1

    def execute(self):

        if self.code.instructions is None:
            raise ValueError("Please read source file first using read_source method or set isntructions using the set_instructions method.")

        try:
            self.interpret()

        except SyntaxError as e:
            print(e)

        if self.live == False:
            self.reset()

    def live_interpreter(self):

        print("Zib Zib Live Interpreter\nWritten by: MaxV <3\n")
        code_to_run = ""

        while True:

            code_input = input(">>> ")

            match code_input.lower():
                case "exit":
                    break

                case "run":
                    self.code.set_insturctions(code_to_run)
                    try:
                        self.execute()
                        print()
                    except SyntaxError as e:
                        print(e)
                    finally:
                        code_to_run = ""

                case "ptr":
                    print(f"Pointer Position: {self.memory.get_pointer_position()}")

                case "mmb":
                    print(f"Memory Block Value: {self.memory.get_block_value()}")

                case "pci":
                    print("Code Instructions:")
                    if code_to_run != "":
                        print(f"\n{code_to_run}")
                    else:
                        print("\n None")

                case "rst":
                    self.memory.reset()
                    print("Memory reset successfully.")

                case "rsc":
                    code_to_run = ""
                    print("Code reset successfully.")

                case _:
                    code_to_run += code_input + '\n'

if __name__ == "__main__":

    args = sys.argv
    file_to_run = ""

    if len(args) >= 2:
        file_to_run = args[1]

        zib_interpreter = Interpreter(file_to_run)

        zib_interpreter.read_source()

        try:
            zib_interpreter.execute()

        except ValueError as e:
            print(e)
            exit(1)

        else:
            exit(0)

    zib_interpreter = Interpreter(live=True)
    zib_interpreter.live_interpreter()

