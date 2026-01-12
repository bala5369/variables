Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a,b,c=100
Traceback (most recent call last):
  File "<pyshell#0>", line 1, in <module>
    a,b,c=100
TypeError: cannot unpack non-iterable int object
>>> a,b,c=100,100,100
>>> print(a,b,c)
100 100 100
>>> a=b=c=100
>>> print(a,b,c)
100 100 100
