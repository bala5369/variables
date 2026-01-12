Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #complex
>>> complex(6)
(6+0j)
>>> complex(5.6)
(5.6+0j)
>>> comlplex("pooja")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    comlplex("pooja")
NameError: name 'comlplex' is not defined. Did you mean: 'complex'?
>>> complex(7+9j)
(7+9j)
>>> complex(True)
(1+0j)
>>> complex(False)
0j
