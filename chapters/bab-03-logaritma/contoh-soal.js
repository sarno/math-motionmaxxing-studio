const main = document.getElementById('main');
const fps = 30;
const frame = seconds => Math.round(seconds * fps);

function element(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text) node.textContent = text;
  return node;
}

async function readJson(path) {
  const response = await fetch(path);
  if (!response.ok) throw new Error('Tidak bisa membaca ' + path);
  return response.json();
}

function mathNode(formula, className = 'math') {
  const host = element('div', className);
  katex.render(formula, host, { throwOnError: true });
  return host;
}

function presenter(withVoice) {
  const host = element('div', 'presenter');
  const image = element('img');
  image.src = '../../../assets/presenter-azzam.png';
  image.alt = 'Azzam';
  host.append(image);
  if (withVoice) {
    const pill = element('div', 'voice');
    pill.setAttribute('aria-hidden', 'true');
    pill.append(element('i'), element('i'), element('i'));
    host.append(pill);
  }
  return host;
}

function questionRows(lesson) {
  const list = element('div', 'questions');
  list.append(...lesson.question.map((formula, i) => mathNode(formula, i === 0 ? 'math lead' : 'math')));
  return list;
}

function showThumbnail(lesson) {
  const title = element('h1', 'headline', lesson.title);
  const card = element('div', 'card');
  card.append(questionRows(lesson));
  main.append(title, presenter(false), card);
}

function addScenes(lesson) {
  return lesson.beats.map((beat, i) => {
    const closing = i === lesson.beats.length - 1;
    const section = element('section', closing ? 'scene finish' : 'scene');
    const heading = element('h1', 'headline', beat.title);
    const card = element('div', 'card');
    const badge = closing ? 'Jawaban ' + lesson.answer + ' · ' + beat.tag : beat.tag;
    card.append(element('div', 'tag', badge));
    let rows;
    if (i === 0) {
      const question = questionRows(lesson);
      rows = [...question.children];
      const choices = element('div', 'choices');
      for (const [index, option] of lesson.options.entries()) {
        const choice = element('div', 'choice');
        choice.append(element('b', '', 'ABCDE'[index]), mathNode(option, 'option'));
        choices.append(choice);
      }
      card.append(element('p', 'prompt', lesson.prompt), question, choices);
    } else {
      rows = beat.rows.map((formula, index) => mathNode(formula, index === 0 ? 'math lead' : 'math'));
      card.append(...rows, element('p', 'note', beat.note));
    }
    section.append(heading, card);
    main.append(section);
    return { section, heading, card, rows, closing };
  });
}

function fitFormulas() {
  for (const row of main.querySelectorAll('.math, .option')) {
    const bounds = row.getBoundingClientRect();
    const actual = row.querySelector('.katex').getBoundingClientRect();
    const available = bounds.width - 30;
    if (row.classList.contains('math') && actual.width > available) {
      row.style.fontSize = parseFloat(getComputedStyle(row).fontSize) * available / actual.width + 'px';
    }
  }
}

function drawAnnotation(M, scene, startFrame) {
  const svgNS = 'http://www.w3.org/2000/svg';
  const svg = document.createElementNS(svgNS, 'svg');
  const line = document.createElementNS(svgNS, 'path');
  svg.classList.add('doodle');
  const cardBounds = scene.card.getBoundingClientRect();
  const r = scene.rows[0].querySelector('.katex').getBoundingClientRect();
  const x = r.left - cardBounds.left;
  const y = r.bottom - cardBounds.top + 7;
  const w = r.width;
  if (scene.closing) {
    const centerY = y - r.height / 2 - 6;
    const centerX = x + w / 2;
    const rx = w / 2 + 18;
    const ry = r.height / 2 + 11;
    line.setAttribute('d', [
      'M', centerX-rx, centerY,
      'C', centerX-rx,centerY-1.3*ry,centerX+rx,centerY-1.35*ry,centerX+rx,centerY,
      'S', centerX-rx,centerY+1.3*ry,centerX-rx,centerY+1,
    ].join(' '));
  } else {
    line.setAttribute('d', [
      'M', x,y, 'q', w*.25,9,w*.51,1,'t',w*.49,-2,
    ].join(' '));
  }
  svg.append(line);
  scene.card.append(svg);
  const length = line.getTotalLength();
  line.style.strokeDasharray = length;
  const at = startFrame + 17;
  M.kf(line, 'strokeDashoffset', [[0,length],[at,length],[at+18,0]]);
}

function addCaption(M, host, group, endFrame) {
  const caption = element('div', 'caption');
  const line = element('div');
  caption.append(line);
  host.append(caption);
  const from = frame(group[0].start);
  M.show(caption, from, Math.max(from+1,endFrame));
  for (const [index, word] of group.entries()) {
    if (index) line.append(' ');
    const token = element('span','',word.word);
    line.append(token);
    const begin = frame(word.start);
    const end = Math.max(begin+1,frame(word.end));
    M.kf(token,'color',[
      [0,'#f5f7ff'],[Math.max(0,begin-1),'#f5f7ff'],[begin,'#ffda77'],[end,'#ffda77'],[end+1,'#f5f7ff'],
    ]);
  }
}

function cueCaptions(M, host, spoken, endFrame) {
  let i=0;
  while (i<spoken.length) {
    let j=i+1;
    let width=spoken[i].word.length;
    while (j<spoken.length && j-i<5 && width+spoken[j].word.length<=32) {
      width+=spoken[j].word.length+1;
      j++;
    }
    const close = spoken[j] ? frame(spoken[j].start) : frame(spoken[j-1].end)+3;
    addCaption(M,host,spoken.slice(i,j),Math.min(close,endFrame));
    i=j;
  }
}

function animatePresenter(M, hero, lines, words) {
  const keys = [[0,0]];
  for (const [i,line] of lines.entries()) {
    const start=frame(line.start);
    keys.push([start,0],[start+12,i%2 ? -2.4 : 2.4,'softLand'],[frame(line.end),0,'softLand']);
  }
  M.kf(hero,'rotation',keys);
  for (const [i,bar] of [...hero.querySelectorAll('i')].entries()) {
    const levels = new Map([[0,0.25]]);
    for (const [n,word] of words.entries()) {
      const start=frame(word.start);
      const end=frame(word.end);
      const peak=Math.round((start+end)/2);
      levels.set(start,.25);
      if (peak>start && peak<end) levels.set(peak,[.85,.48,.7][(i+n)%3]);
      levels.set(end,.25);
    }
    M.kf(bar,'scaleY',[...levels].sort((a,b)=>a[0]-b[0]));
  }
}

async function initialize() {
  const lesson=await readJson('lesson.json');
  main.style.setProperty('--accent',lesson.accent);
  const series=element('header','series');
  series.append(element('span','', 'Soal ' + String(lesson.number).padStart(2,'0')),document.createTextNode('Logaritma'));
  main.append(element('div','backdrop'),series);
  const width=Number(main.dataset.width);
  const height=Number(main.dataset.height);
  if (main.classList.contains('thumbnail')) {
    showThumbnail(lesson);
    await document.fonts.ready;
    fitFormulas();
    Motion.film({fps,width,height,duration:1});
    return;
  }
  const [lines,words]=await Promise.all([readJson('audio/vo.lines.json'),readJson('audio/vo.words.json')]);
  if (lines.length!==lesson.beats.length) throw new Error('Jumlah beat tidak sesuai dengan narasi.');
  const scenes=addScenes(lesson);
  const hero=presenter(true);
  const captions=element('div','captions');
  const progress=element('div','progress');
  const fill=element('div');
  progress.append(fill);
  main.append(hero,captions,progress);
  await document.fonts.ready;
  fitFormulas();
  const end=Math.ceil((lines.at(-1).end+1.13)*fps);
  const M=Motion.film({fps,width,height,duration:end/fps});
  scenes.forEach((scene,i)=>{
    const line=lines[i];
    const start=Math.max(0,frame(line.start)-4);
    const stop=lines[i+1] ? frame(lines[i+1].start)-4 : end;
    M.show(scene.section,start,stop);
    M.enter(scene.heading,{at:start,frames:10,from:{y:20,opacity:0}});
    M.enter(scene.card,{at:start,frames:12,from:{y:28,opacity:0}});
    drawAnnotation(M,scene,start);
    if (i) {
      scene.rows.slice(1).forEach((row,j)=>{
        const at=start+Math.round((frame(line.end)-start)*(j+1)/(scene.rows.length+1));
        M.enter(row,{at,frames:12,from:{y:16,opacity:0}});
      });
    } else {
      const choices=scene.card.querySelectorAll('.choice');
      choices.forEach((choice,j)=>M.enter(choice,{at:start+16+j*6,frames:11,from:{y:9,opacity:0}}));
    }
    const spoken=words.filter(word=>word.start>=line.start-.005&&word.start<line.end);
    cueCaptions(M,captions,spoken,stop);
    const cardBounds=scene.card.getBoundingClientRect();
    if (cardBounds.bottom>1540) console.error('Kartu terlalu dekat dengan caption pada beat '+(i+1));
  });
  animatePresenter(M,hero,lines,words);
  M.kf(fill,'scaleX',[[0,0],[end-1,1]]);
  M.seek(0);
}

window.__ready=initialize();
