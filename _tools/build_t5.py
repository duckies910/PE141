import sys;sys.path.insert(0,'.')
import b10
h=open('t4/r10.html',encoding='utf-8').read()
desc=open('t5/d1.txt',encoding='utf-8').read().strip()
out=b10.build_file(h,desc)
open('t5/r1.html','w',encoding='utf-8').write(out)
print(len(out),out.count('<details'),out.count('</details>'))
