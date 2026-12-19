import sys, os
URL=os.environ.get('URL','https://brisa-gallegos.vercel.app')
WA=os.environ.get('WA','')
FB=os.environ.get('FB','https://www.facebook.com/search/top?q=Brisa%20Gallegos%20A.')
s=open('index.src.html').read()
for k,v in {'{{SECCP}}':open('data/secc_paths.txt').read(),'{{DIST}}':open('data/dist.txt').read(),'{{URL}}':URL,'{{WA}}':WA,'{{FB}}':FB}.items(): s=s.replace(k,v)
open(sys.argv[1] if len(sys.argv)>1 else 'index.html','w').write(s)
open('robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n')
open('sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{URL}/</loc></url></urlset>\n')
