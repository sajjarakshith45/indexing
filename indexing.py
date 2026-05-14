Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#INDEXING
a="vijayawada"
a[5]
'a'
a[8]
'd'
a[0]
'v'
a[0123456]
SyntaxError: leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]+a[6]
'vijayaw'
a="I am in class"
a[8]+a[9]+a[10]+a[11]+a[12]
'class'
a[2]+a[3]
'am'
a[5]+a[6]
'in'
a[1]
' '
a[1]+a[4]+a[7]
'   '
a="Simple is better than complex"
b="Vijayawada is a royal city"
a[0]
'S'
a[22]+a[23]+a[24]+a[25]+a[26]+a[27]+a[28]
'complex'
a[10]+a[11]+a[12]+a[13]+a[14]+a[15]
'better'
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'Simple'
b[22]+b[23]+b[24]+b[25]
'city'
b[16]+b[17]+b[18]+b[19]+b[20]
'royal'
b[11]+b[12]
'is'
a="codegnan it solutions"
a[-9]+a[-8]+a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'solutions'
a[-14]
'n'
a[-21]+a[-22]+a[-23]+a[-22]+a[-21]+a[-20]+a[-19]+a[-18]+a[-17]+a[-16]+a[-15]+a[-14]
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    a[-21]+a[-22]+a[-23]+a[-22]+a[-21]+a[-20]+a[-19]+a[-18]+a[-17]+a[-16]+a[-15]+a[-14]
IndexError: string index out of range
>>> a[-22]+a[-23]+a[-22]+a[-21]+a[-20]+a[-19]+a[-18]+a[-17]+a[-16]+a[-15]+a[-14]
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    a[-22]+a[-23]+a[-22]+a[-21]+a[-20]+a[-19]+a[-18]+a[-17]+a[-16]+a[-15]+a[-14]
IndexError: string index out of range
>>> a[-21]+a[-22]+a[-22]+a[-21]+a[-20]+a[-19]+a[-18]+a[-17]+a[-16]+a[-15]+a[-14]
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    a[-21]+a[-22]+a[-22]+a[-21]+a[-20]+a[-19]+a[-18]+a[-17]+a[-16]+a[-15]+a[-14]
IndexError: string index out of range
>>> a[-21]+a[-20]+a[-19]+a[-18]+a[-17]+a[-16]+a[-15]+a[-14]
'codegnan'
>>> b="vizag is a city of destiny"
>>> b[-7]+b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'destiny'
>>> b[-15]+b[-14]+b[-13]+b[-12]
'city'
>>> b[-26]+b[-25]
'vi'
>>> b[-26]+b[-25]+b[-24]+b[-23]+b[-22]
'vizag'
