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
zIb - Print current block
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