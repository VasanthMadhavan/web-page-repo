import sys
import cowsay


# print(dir(cowsay))
if len(sys.argv) == 2:
    cowsay.trex("hello " + sys.argv[1])
