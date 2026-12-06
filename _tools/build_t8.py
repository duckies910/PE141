import sys;sys.path.insert(0,'.')
import b14,b16
h=open('t4/r11.html',encoding='utf-8').read()
desc=open('t8/d1.txt',encoding='utf-8').read().strip()
out=b14.build_ext(h,b16.CFG_GND,desc)
open('t8/r1.html','w',encoding='utf-8').write(out)
print(len(out),out.count('<details'),out.count('</details>'))
