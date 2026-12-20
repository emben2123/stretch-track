"""Run after editing index.html: updates the script hash in the Content-Security-Policy."""
import re,hashlib,base64,sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(p).read()
m=re.search(r'<script>(.*?)</script>',s,re.S)
h='sha256-'+base64.b64encode(hashlib.sha256(m.group(1).encode()).digest()).decode()
s2=re.sub(r"script-src 'sha256-[^']+'",f"script-src '{h}'",s)
open(p,'w').write(s2);print('hash',h,'changed' if s2!=s else 'unchanged')
