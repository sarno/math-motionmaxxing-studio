const scenes = [
  {
    theme: 'hook', tag: 'Tebak pangkatnya', title: 'Dua pangkat berapa?',
    math: ['2^{\\color{#ffd678}{?}} = 8'], layout: 'hero',
  },
  {
    tag: 'Pengertian', title: 'Log mencari pangkat',
    math: [
      '\\color{#7debe4}{2}^{\\color{#ffd678}{3}}=\\color{#c6baff}{8}',
      '\\log_{\\color{#7debe4}{2}}\\color{#c6baff}{8}=\\color{#ffd678}{3}',
      'a^c=b\\;\\Longleftrightarrow\\;\\log_a b=c',
    ], layout: 'conversion',
  },
  {
    tag: 'Cara baca', title: 'Dua cara menulis basis',
    math: ['{}^{2}\\!\\log 8=\\log_{2}8', '{}^{a}\\!\\log b=\\log_a b'],
    note: 'Kiri atas di buku, kanan bawah di video.',
  },
  {
    tag: 'Syarat di bilangan real', title: 'Kapan log boleh dipakai?',
    math: ['\\log_{\\color{#7debe4}{a}}\\color{#c6baff}{b}', 'a>0,\\quad a\\ne 1', 'b>0'],
    note: 'Contoh basis yang gugur: 1.',
  },
  {
    theme: 'rules', tag: 'Basis sama', title: 'Tambah jadi kali',
    math: ['\\log_a x+\\log_a y=\\log_a(xy)', '\\log_2 4+\\log_2 8=\\log_2(4\\cdot8)', '=\\log_2 32'],
    note: 'Syarat: x dan y positif.',
  },
  {
    theme: 'rules', tag: 'Jebakan', title: 'Cek lewat pangkat', layout: 'compare',
    math: ['2+3=5\\quad\\Longrightarrow\\quad2^5=32', '\\log_2 4+\\log_2 8\\ne\\log_2(4+8)'],
    note: 'Jumlah pangkat membuat hasil pangkatnya dikali.',
  },
  {
    theme: 'rules', tag: 'Basis sama', title: 'Kurang jadi bagi',
    math: ['\\log_a x-\\log_a y=\\log_a\\!\\left(\\frac{x}{y}\\right)', '\\log_2 8-\\log_2 4=\\log_2\\!\\left(\\frac{8}{4}\\right)', '=\\log_2 2=1'],
    note: 'Syarat: x dan y positif.',
  },
  {
    theme: 'rules', tag: 'Pangkat satu', title: 'Log dari basisnya',
    math: ['\\log_a a=1', '2^1=2\\;\\Longrightarrow\\;\\log_2 2=1'],
  },
  {
    theme: 'powers', tag: 'Pangkat argumen', title: 'Pangkat turun jadi pengali',
    math: ['\\log_a(x^n)=n\\log_a x', '\\log_2(8^2)=2\\log_2 8', '=2\\cdot3=6'],
    note: 'Aturan ini dipakai untuk x positif.',
  },
  {
    theme: 'powers', tag: 'Pangkat basis dan argumen', title: 'Ambil rasio pangkat',
    math: ['\\log_{a^n}(b^m)=\\frac{m}{n}\\log_a b', '\\log_{2^3}(8^2)=\\frac{2}{3}\\log_2 8=2', '8^2=64\\quad\\Rightarrow\\quad\\log_8 64=2'],
    note: 'Pangkat basis n ≠ 0.',
  },
  {
    theme: 'powers', tag: 'Kasus khusus', title: 'Kalau pangkatnya sama?',
    math: ['\\log_{a^n}(b^n)=\\log_a b', '\\log_4 64=\\log_2 8=3'],
    note: 'Contoh ini memakai pangkat 2 pada basis dan argumen.',
  },
  {
    theme: 'bases', tag: 'Perubahan basis', title: 'Ganti basis lewat pecahan',
    math: ['\\log_a b=\\frac{\\log_c b}{\\log_c a}', '\\log_4 8=\\frac{\\log_2 8}{\\log_2 4}', '=\\frac{3}{2}'],
    note: 'Basis baru c harus positif dan berbeda dari 1.',
  },
  {
    theme: 'bases', tag: 'Kebalikan', title: 'Tukar basis dan argumen',
    math: ['\\log_a b=\\frac{1}{\\log_b a}', '\\log_4 8=\\frac32\\quad\\Longleftrightarrow\\quad\\log_8 4=\\frac23'],
    note: 'Kedua bilangan harus valid sebagai basis.',
  },
  {
    theme: 'bases', tag: 'Rantai log', title: 'Rantai yang bisa dipendekkan', layout: 'compact',
    math: [
      '\\log_a b\\cdot\\log_b c\\cdot\\log_c d=\\log_a d',
      '\\log_2 4\\cdot\\log_4 16\\cdot\\log_{16}256',
      '\\frac{\\cancel{\\log_2 4}}{1}\\cdot\\frac{\\cancel{\\log_2 16}}{\\cancel{\\log_2 4}}\\cdot\\frac{\\log_2 256}{\\cancel{\\log_2 16}}',
      '=\\log_2 256=8',
    ], note: 'Faktor log₂ 4 dan log₂ 16 saling habis.',
  },
  {
    theme: 'final', tag: 'Log dan pangkat', title: 'Balik ke angka semula',
    math: ['a^{\\log_a y}=y', '2^{\\log_2 8}=2^3=8'],
    note: 'Basis pangkat dan basis log harus sama.',
  },
  {
    theme: 'final', tag: 'Pertukaran silang', title: 'Basisnya boleh bertukar',
    math: ['c^{\\log_a b}=b^{\\log_a c}', '4^{\\log_2 8}=8^{\\log_2 4}', '4^3=8^2=64'],
    note: 'Basis log tetap a. Bilangan b dan c positif.',
  },
  {
    theme: 'final', tag: 'Tebak jawabannya', title: 'Kalau hasilnya seperempat?',
    math: ['\\log_2\\!\\left(\\frac14\\right)={\\color{#ffd678}{?}}'], layout: 'hero',
  },
  {
    theme: 'final', tag: 'Trik kilat', title: 'Tanya pangkatnya',
    math: ['\\log_2\\!\\left(\\frac14\\right)=-2', '2^{-2}=\\frac{1}{2^2}=\\frac14'],
    note: 'Basisnya harus dipangkatkan berapa?',
  },
];

const fps = 30;
const toFrame = time => Math.round(time * fps);

async function start() {
  const [lines, words] = await Promise.all(['lines', 'words'].map(async name => {
    const response = await fetch('audio/vo.' + name + '.json');
    if (!response.ok) throw new Error('Data waktu narasi tidak bisa dibaca: ' + name);
    return response.json();
  }));
  if (lines.length !== scenes.length) throw new Error('Jumlah adegan dan baris narasi berbeda.');

  const end = Math.ceil((lines.at(-1).end + 1.05) * fps);
  const M = Motion.film({ fps, duration: end / fps, width: 1080, height: 1920 });
  const slides = document.getElementById('slides');
  const captions = document.getElementById('captions');
  const svgNS = 'http://www.w3.org/2000/svg';
  const staged = [];

  for (const [index, scene] of scenes.entries()) {
    const line = lines[index];
    const startFrame = index === 0 ? 0 : toFrame(line.start) - 4;
    const next = lines[index + 1];
    const endFrame = next ? toFrame(next.start) - 4 : end;
    const section = document.createElement('section');
    section.className = ['scene', scene.theme, scene.layout].filter(Boolean).join(' ');
    section.innerHTML = '<h1 class="heading"></h1><div class="card"><div class="tag"></div></div>';
    const heading = section.firstElementChild;
    heading.textContent = scene.title;
    const card = section.lastElementChild;
    card.firstElementChild.textContent = scene.tag;
    const formulae = scene.math.map((formula, rowIndex) => {
      const row = document.createElement('div');
      row.className = rowIndex === 0 ? 'math first' : 'math';
      katex.render(formula, row, { throwOnError: true });
      card.append(row);
      return row;
    });
    if (scene.note) {
      const note = document.createElement('p');
      note.className = 'note';
      note.textContent = scene.note;
      card.append(note);
    }
    if (scene.layout === 'conversion') {
      const legend = document.createElement('div');
      legend.className = 'legend';
      legend.innerHTML = '<span>2 · basis</span><span>8 · argumen</span><span>3 · pangkat</span>';
      card.append(legend);
    }
    const svg = document.createElementNS(svgNS, 'svg');
    svg.classList.add('doodle');
    card.append(svg);
    slides.append(section);
    staged.push({ section, heading, card, formulae, svg, line, startFrame, endFrame });
  }

  await document.fonts.ready;
  for (const { section, heading, card, formulae, svg, line, startFrame, endFrame } of staged) {
    const outline = formulae[0].querySelector('.katex').getBoundingClientRect();
    const box = card.getBoundingClientRect();
    const x = outline.left - box.left;
    const y = outline.bottom - box.top + 8;
    const width = outline.width;
    const underline = document.createElementNS(svgNS, 'path');
    underline.setAttribute('d', 'M ' + x + ' ' + y + ' q ' + width * 0.24 + ' 7 ' + width * 0.48 + ' 1 t ' + width * 0.52 + ' -2');
    svg.append(underline);
    const length = underline.getTotalLength();
    underline.style.strokeDasharray = length;

    M.show(section, startFrame, endFrame);
    M.enter(heading, { at: startFrame, frames: 10, from: { y: 20, opacity: 0 } });
    M.enter(card, { at: startFrame, frames: 13, from: { y: 32, opacity: 0 } });
    const drawFrame = startFrame + 18;
    M.kf(underline, 'strokeDashoffset', [[0, length], [drawFrame, length], [drawFrame + 17, 0]]);
    const speechEnd = toFrame(line.end);
    formulae.slice(1).forEach((row, index) => {
      const cue = startFrame + Math.round((speechEnd - startFrame) * (index + 1) / formulae.length);
      M.enter(row, { at: cue, frames: 10, from: { y: 18, opacity: 0 } });
    });

    const spoken = words.filter(word => word.start >= line.start - 0.005 && word.start <= line.end);
    let offset = 0;
    while (offset < spoken.length) {
      let stop = offset + 1;
      let chars = spoken[offset].word.length;
      while (stop < spoken.length && stop - offset < 5 && chars + spoken[stop].word.length < 31) {
        chars += spoken[stop].word.length + 1;
        stop++;
      }
      const group = spoken.slice(offset, stop);
      const caption = document.createElement('div');
      caption.className = 'caption';
      const text = document.createElement('span');
      caption.append(text);
      captions.append(caption);
      const begin = toFrame(group[0].start);
      const stopFrame = spoken[stop] ? toFrame(spoken[stop].start) : toFrame(group.at(-1).end) + 3;
      M.show(caption, begin, Math.min(endFrame, stopFrame));
      for (const [index, word] of group.entries()) {
        const token = document.createElement('span');
        token.textContent = word.word;
        if (index) text.append(' ');
        text.append(token);
        const on = toFrame(word.start);
        const off = toFrame(word.end);
        M.kf(token, 'color', [[0, '#ffffff'], [Math.max(0, on - 1), '#ffffff'], [on, '#ffd678'], [off, '#ffd678'], [off + 1, '#ffffff']]);
      }
      offset = stop;
    }
  }

  M.kf('#fill', 'scaleX', [[0, 0], [end - 1, 1]]);
  const avatarKeys = [[0, 0]];
  lines.forEach((line, index) => {
    const begin = toFrame(line.start);
    const finish = toFrame(line.end);
    avatarKeys.push([begin, 0], [begin + 10, index % 2 ? -2.5 : 2.5, 'softLand'], [finish, 0, 'softLand']);
  });
  M.kf('#presenter', 'rotation', avatarKeys);
  document.querySelectorAll('.voice i').forEach((bar, index) => {
    const keys = new Map([[0, 0.25]]);
    words.forEach((word, wordIndex) => {
      const begin = toFrame(word.start);
      const finish = toFrame(word.end);
      keys.set(begin, 0.28);
      const center = Math.round((begin + finish) / 2);
      if (center > begin && center < finish) keys.set(center, [0.92, 0.5, 0.73][(wordIndex + index) % 3]);
      keys.set(finish, 0.25);
    });
    M.kf(bar, 'scaleY', [...keys].sort((a, b) => a[0] - b[0]));
  });
  M.seek(0);
}
window.__ready = start();
