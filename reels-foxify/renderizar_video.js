// Transforma a animação (barbearia-reels.html) no vídeo sem som foxify-reels-barbearia.mp4.
// Use depois de mudar legendas, cores ou tempos no HTML.   node renderizar_video.js   (~3 min)
const puppeteer = require('puppeteer-core');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

const FPS = 30, DUR = 42;
const HTML = path.join(__dirname, 'barbearia-reels.html');
const SAIDA = path.join(__dirname, 'foxify-reels-barbearia.mp4');
const NAVEGADOR = [
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
].find(fs.existsSync);

(async () => {
  const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', FPS, '-i', '-',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart', SAIDA],
    { stdio: ['pipe', 'inherit', 'inherit'] });
  const b = await puppeteer.launch({ executablePath: NAVEGADOR, headless: 'new' });
  const p = await b.newPage();
  await p.setViewport({ width: 1080, height: 1920 });
  await p.goto('file:///' + HTML.replace(/\\/g, '/') + '?export', { waitUntil: 'networkidle0' });
  await p.evaluate(() => window.__ready);
  const total = FPS * DUR;
  for (let i = 0; i < total; i++) {
    await p.evaluate(t => window.seek(t), i / FPS);
    const img = await p.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(img)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 90 === 0) process.stdout.write(`\rrenderizando ${Math.round(100 * i / total)}%`);
  }
  const fim = new Promise(r => ff.on('close', r));
  ff.stdin.end();
  await b.close();
  const c = await fim;
  console.log(c === 0 ? `\rPronto: ${path.basename(SAIDA)}            ` : `\rffmpeg falhou (${c})`);
  process.exitCode = c;
})();
