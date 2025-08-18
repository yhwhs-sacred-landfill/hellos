# c-lib

## build
gcc -fPIC -shared -o libhello.so hello.c
gcc -o c-lib c-lib.c -L. -lhello
LD_LIBRARY_PATH=$PWD ./c-lib

## install
Put c-lib somewhere in your PATH
Put libhello.so somewhere in your LD_LIBRARY_PATH
