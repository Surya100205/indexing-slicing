Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
b=4
a&b
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    a&b
NameError: name 'a' is not defined
a=2
b=4
a&b
0
a=5
b=7
a&b
5
bin(2)
'0b10'
bin(5)
'0b101'
a&b
5
a=bin(2)
b=bin(5)
a&b
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    a&b
TypeError: unsupported operand type(s) for &: 'str' and 'str'
a=2
b=5
bin(a)
'0b10'
bin(a)&bin(b)
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    bin(a)&bin(b)
TypeError: unsupported operand type(s) for &: 'str' and 'str'
a=8
b=9
bin(a)
'0b1000'
bin(b)
'0b1001'
a&b
8
eesbin
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    eesbin
NameError: name 'eesbin' is not defined


a=4
b=6
a\|b
SyntaxError: unexpected character after line continuation character
a||b
SyntaxError: invalid syntax

a|b
6
a=8
b=10
a|b
10
bin(a)
'0b1000'


a=4
a<<3
32
a=8
a<3
False
a<<3
64
====-=++++64
SyntaxError: invalid syntax

a>>2
2
a=8
a>>3
1



aa="vijayawada"
aa[3]
'a'
aa[-3]
'a'
aa[1,2]
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    aa[1,2]
TypeError: string indices must be integers, not 'tuple'



a=
SyntaxError: invalid syntax
a="i an in class"
a[1]+a[2]+a[3]+a[4]
' an '
a[0]+a[1]+a[2]+a[3]
'i an'
a[-3
  a[-3]
  
SyntaxError: '[' was never closed
a[-3]
  
'a'
a="simple is better than complex"
  
a[23]+a[24]+a[25]+a[26]+a[27]+a[28]+a[29]+a[30]
  
Traceback (most recent call last):
  File "<pyshell#66>", line 1, in <module>
    a[23]+a[24]+a[25]+a[26]+a[27]+a[28]+a[29]+a[30]
IndexError: string index out of range
a[23]+a[24]+a[25]+a[26]+a[27]+a[28]+a[29]
  
Traceback (most recent call last):
  File "<pyshell#67>", line 1, in <module>
    a[23]+a[24]+a[25]+a[26]+a[27]+a[28]+a[29]
IndexError: string index out of range
a[22]+a[23]+a[24]+a[25]+a[26]+a[27]+a[28]
  
'complex'
a[11]+a[12]+a[13]+a[14]+a[15]+a[16]
  
'etter '
a[10]+a[11]+a[12]+a[13]+a[14]+a[15]+a[16]
  
'better '
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
  
'simple'
b="vijayawada is a royal city"
  
b[16]+b[17]+b[18]+b[19]+b[20]
  
'royal'
b[22]+b[23]+b[24]+b[25]
  
'city'

c="vizag is a city of destiny"
  
c[-1]+c[-2]+c[-3]+c[-4]+c[-5]+c[-6]+c[-7]
  
'ynitsed'
c[-7]+c[-6]+c[-5]+c[-4]+c[-3]+c[-2]+c[-1]
  
'destiny'
c[-15]+c[-14]+c[-13]+c[-12]
  
'city'
c[-26]+c[-25]+c[-24]+c[-23]+c[-22]
  
'vizag'


#slicing
  
a="codegnan"
  
a[1:4]
  
'ode'
a[0:4]
  
'code'
b="work hard until you succeed"
  
a[20:27]
  
''
b[20:27]
  
'succeed'
b[12:15]
  
'til'
c="the art of code"
  
c[-1:-4]
  
''
c[-1,-4]
  
Traceback (most recent call last):
  File "<pyshell#95>", line 1, in <module>
    c[-1,-4]
TypeError: string indices must be integers, not 'tuple'
c[-4:]
  
'code'
c[-15:]
  
'the art of code'
c[-15:-12]
  
'the'
c[-15:12]
...   
'the art of c'
>>> s="time is very precious"
...   
>>> s.len()
...   
Traceback (most recent call last):
  File "<pyshell#101>", line 1, in <module>
    s.len()
AttributeError: 'str' object has no attribute 'len'
>>> s.len
...   
Traceback (most recent call last):
  File "<pyshell#102>", line 1, in <module>
    s.len
AttributeError: 'str' object has no attribute 'len'
>>> print(s.len())
...   
Traceback (most recent call last):
  File "<pyshell#103>", line 1, in <module>
    print(s.len())
AttributeError: 'str' object has no attribute 'len'
>>> a[-13:-9]
...   
''
>>> s="time is very precious"
...   
>>> s[-13:-9]
...   
'very'
>>> len(s)
...   
21
>>> a[-21:-17]
...   
''
>>> s[-21:-17]
...   
'time'
