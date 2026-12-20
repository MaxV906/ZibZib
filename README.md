# Zib Zib Interpreter

![Screenshot](images/zibzib.jpg)

A variation of the brainfuck programming langauge created in Python.

# Zib Zib Instructions
```
zib - Start Loop
ZIB - End Loop
Zib - Go to the left block
ziB - Go to the right block
zIB - Decrement block value
ZIb - Increment block value
<<<<<<< HEAD
zIb - Print current block
=======
ZiB - Print current block
zIb - User Input
```
# Live Interpreter exclusive commands:
```
ptr -> Print Pointer Position
mmb -> Print Block Value
rst -> Reset Memory
rsc -> Reset Code
pci -> Print Code Instructions
run -> Run the program
exit -> Exit Live Interpreter
>>>>>>> d7946f0 (Update README.md)
```
# Usage

Add execute permitin

```bash
chmod +x zibzib.py
```

Then run it:

To run and execute code from a file add it as a command argument:

```bash
./zibzib.py hellozib.zib
```

To run a live interpreter run without any arguments:

```bash
./zibzib.py
```