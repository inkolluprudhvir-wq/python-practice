>>> a=10
>>> print(a)
10
>>> 
 RESTART: C:/Users/Lenovo/OneDrive/Desktop/practice python/practice python.py 
10
>>> a=b=10
>>> print(a)
10
>>> print(b)
10
>>> a,b,c=10,20,30
>>> print(a)
10
>>> print(b)
20
>>> print(c)
30
>>> if=10
SyntaxError: invalid syntax
>>> -age=18
SyntaxError: can't assign to operator
>>> age=18
>>> print(age)
18
>>> age-8=24
SyntaxError: can't assign to operator
>>> a=10
>>> b=20
>>> a,b=b,a
>>> print(b)
10
>>> print(a)
20
>>> a=10
>>> b=20
>>> c=..
SyntaxError: invalid syntax
>>> a=10
>>> b=20
>>> c=a;
>>> c=a
>>> b=a
>>> print(c)
10
>>> print(b)
10
>>> a=codegnan
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    a=codegnan
NameError: name 'codegnan' is not defined
>>> a="codegnan"
>>> print(a)
codegnan
>>> print(type(a))
<class 'str'>
>>> a=true
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    a=true
NameError: name 'true' is not defined
>>> a="true"
>>> print(a)
true
>>> print9type(a))
SyntaxError: invalid syntax
>>> a="true"
>>> print(a)
true
>>> print(type(a))
<class 'str'>
>>> a=true
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    a=true
NameError: name 'true' is not defined
>>> a='true'
>>> print(type(a))
<class 'str'>
>>> a=TRUE
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    a=TRUE
NameError: name 'TRUE' is not defined
>>> a='TRUE'
>>> print(a)
TRUE
>>> print(type(a))
<class 'str'>
>>> a= True
>>> print(a)
True
>>> print(type(a))
<class 'bool'>
>>> a= False
>>> print(a)
False
>>> print(type(a))
<class 'bool'>
>>> a=3
>>> a=3+5j
>>> print(type(a))
<class 'complex'>
>>> print(a.real)
3.0
>>> print(a.img)
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    print(a.img)
AttributeError: 'complex' object has no attribute 'img'
>>> print(a.imag)
5.0
>>> 
