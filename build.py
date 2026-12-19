import sys
URL=sys.argv[1] if len(sys.argv)>1 else 'https://brisa-gallegos.vercel.app'
s=open('index.src.html').read().replace('{{SECC}}',open('data/secc.txt').read()).replace('{{DIST}}',open('data/dist.txt').read()).replace('{{URL}}',URL)
open('index.html','w').write(s)
open('robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n')
open('sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{URL}/</loc></url></urlset>\n')
