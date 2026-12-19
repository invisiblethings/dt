import re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
h=open('live-page-2026-12-13.html').read()
c=re.findall(r'<!--kg-card-begin: html-->.*?<!--kg-card-end: html-->',h,re.S); assert len(c)==1; c=c[0]
def R(c,a,b,n=None):
    k=c.count(a); assert k>=1 and (n is None or k==n),(a,k); print(f'{k}x {a} -> {b}'); return c.replace(a,b)
c=R(c,'https://amzn.to/3NSYD8n','https://link.amazon/B0669Sidg')
c=R(c,'https://amzn.to/4oClMcI','https://link.amazon/B03YWGgFD')
c=R(c,'https://amzn.to/4bGtJJC','https://link.amazon/B02vkVv9n')
c=R(c,'https://link.amazon/B03U3FoDf','https://link.amazon/B08WTSQ0x')
c=R(c,'28 lbs','27.8 lb')
print('lbs left',re.findall(r'[\d.]+ lbs?\b',c))
open('article.html','w').write(c)
