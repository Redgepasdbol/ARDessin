// Petit serveur HTTPS local pour AR Dessin (aucune dépendance, Node.js).
const https = require('https');
const fs = require('fs');
const os = require('os');
const path = require('path');

const PORT = parseInt(process.argv[2], 10) || 8443;
const APP = path.join(__dirname, 'app');
// Liste fermée : seuls les fichiers de l'application sont servis.
const FILES = {
  '/': ['index.html', 'text/html; charset=utf-8'],
  '/index.html': ['index.html', 'text/html; charset=utf-8'],
  '/sw.js': ['sw.js', 'text/javascript'],
  '/manifest.webmanifest': ['manifest.webmanifest', 'application/manifest+json'],
  '/icon-180.png': ['icon-180.png', 'image/png'],
  '/icon-192.png': ['icon-192.png', 'image/png'],
  '/icon-512.png': ['icon-512.png', 'image/png'],
};

https.createServer({
  cert: fs.readFileSync(path.join(__dirname, 'cert.pem')),
  key: fs.readFileSync(path.join(__dirname, 'key.pem')),
}, (req, res) => {
  const f = FILES[req.url.split('?')[0]];
  if (!f) { res.writeHead(404); res.end('404'); return; }
  res.writeHead(200, { 'Content-Type': f[1], 'Cache-Control': 'no-cache' });
  fs.createReadStream(path.join(APP, f[0])).pipe(res);
}).listen(PORT, '0.0.0.0', () => {
  const ips = [];
  for (const list of Object.values(os.networkInterfaces()))
    for (const i of list) if (i.family === 'IPv4' && !i.internal) ips.push(i.address);
  console.log('\n  AR Dessin est en marche.\n');
  console.log('  Sur le telephone (meme Wi-Fi), ouvrez :\n');
  for (const ip of ips.length ? ips : ['<adresse-IP-du-PC>']) console.log(`      https://${ip}:${PORT}`);
  console.log("\n  Au premier acces, acceptez l'avertissement de securite");
  console.log('  (Parametres avances > Continuer vers le site).');
  console.log('\n  Laissez cette fenetre ouverte. Ctrl+C pour arreter.\n');
});
