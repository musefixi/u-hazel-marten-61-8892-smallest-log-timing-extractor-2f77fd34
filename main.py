import re
print('%.10g'%sum(map(float,re.findall(r'took=([\d.]+)ms',open(0).read()))))
