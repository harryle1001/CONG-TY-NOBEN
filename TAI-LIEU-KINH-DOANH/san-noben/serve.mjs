import http from 'http'; import fs from 'fs'; import path from 'path';
const root=path.resolve('anh');
http.createServer((q,s)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));
 s.setHeader('Access-Control-Allow-Origin','*');s.setHeader('Access-Control-Allow-Private-Network','true');
 if(q.method==='OPTIONS'){s.end();return}
 if(!f.startsWith(root)||!fs.existsSync(f)){s.statusCode=404;s.end();return}
 s.setHeader('Content-Type',f.endsWith('.html')?'text/html':'image/jpeg');fs.createReadStream(f).pipe(s);}).listen(5733,'127.0.0.1');
