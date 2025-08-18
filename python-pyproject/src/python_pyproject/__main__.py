import sys
from . import hello

def main(argv=None):
    print("Hello from python-bin-pyproject")
    print(hello())
    return 0

if __name__ == "__main__":
    main(sys.argv[1:])
