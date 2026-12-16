Python 3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

= RESTART: C:/Users/Lenovo/OneDrive/Desktop/practice python/conversion of data types.py
a=100
print(a)
100
print(type(a))
<class 'int'>
a="100"
print(a)
100
print(type(a))
<class 'str'>
a="100"
b=int(a)
print(b)
100
print(type(a))
<class 'str'>
print(type(b))
<class 'int'>
a=100
b=str(a)
print(b)
100
print(type(a))
<class 'int'>
print(type(b))
<class 'str'>
a="codegnan"
print(int(a))
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    print(int(a))
ValueError: invalid literal for int() with base 10: 'codegnan'
a=10
print(int(a))
10
print(float(a))
10.0
a="100"
print(int(a))
100
a=10.66
print(str(a))
10.66
a=10.6
print(str(a))
10.6
a=10.6
b=str(a)
print(b)
10.6
print(type(b))
<class 'str'>
a="100"
print(float(a))
100.0
a=100.0
print(int(a))
100
a=100
print(float(a))
100.0
a=25
print(float(a))
25.0
a=15.8
print(int(a))
15
a=100
b=int(a)
print(str(a))
100
print(type(b))
<class 'int'>
a=200
b=str(a)
print(b)
200
print(type(b))
<class 'str'>
a="250"
b=int(a)
print(a)
250
print(type(b))
<class 'int'>
a="45.5"
b=float(a)
print(a)
45.5
print(type(b))
<class 'float'>
a=1
b=bool(a)
print(type(a))
<class 'int'>
print(type(b))
<class 'bool'>
a=0
b=bool(a)
print(type(a))
<class 'int'>
print(type(b))
<class 'bool'>
a=20
b=complex(a)
print(type(a))
<class 'int'>
print(type(b))
<class 'complex'>
a=12.5
b=str(a)
print(type(a))
<class 'float'>
print(type(b))
<class 'str'>
a="500"
>>> b=float(a)
>>> print(type(a))
<class 'str'>
>>> print(type(b))
<class 'float'>
>>> a="100"
>>> b=int(a)
>>> print(type(a))
<class 'str'>
>>> print(type(b))
<class 'int'>
>>> a=50
>>> b=str(a)
>>> print(type(a))
<class 'int'>
>>> print(type(b))
<class 'str'>
>>> a=25.75
>>> b=int(a)
>>> print(type(a))
<class 'float'>
>>> print(type(b))
<class 'int'>
>>> a="True"
>>> b=bool(a)
>>> print(type(a))
<class 'str'>
>>> print(type(b))
<class 'bool'>
>>> a=0
>>> b=bool(a)
>>> print(type(a))
<class 'int'>
>>> print(type(b))
<class 'bool'>
>>> a = "Hello"
>>> b=list(a)
>>> print(b)
['H', 'e', 'l', 'l', 'o']
>>> print(type(b))
<class 'list'>
>>> a = [10, 20, 30, 40]
>>> b=tuple(a)
>>> print(b)
(10, 20, 30, 40)
>>> print(type(b))
<class 'tuple'>
a = [10, 20, 20, 30, 40, 40]
b=set(a)
print(b)
{40, 10, 20, 30}
print(type(b))
<class 'set'>
a = (100, 200, 300, 400)
b=list(a)
print(b)
[100, 200, 300, 400]
print(type(b))
<class 'list'>
a = "Python"
b=set(a)
print(b)
{'o', 'h', 't', 'P', 'n', 'y'}
print(type(b))
<class 'set'>
a = (10, 20, 20, 30, 40, 40)
b=set(a)
print(b)
{40, 10, 20, 30}
print(type(b))
<class 'set'>
