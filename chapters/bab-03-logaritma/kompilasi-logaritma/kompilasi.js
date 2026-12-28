const main = document.getElementById('main');
const fps = 30;

function element(tag, className, text) {
  const node = document.createElement(tag);
  node.className = className;
  if (text) node.textContent = text;
  return node;
}

function createCard(group, index, thumbnail) {
  const section = element('section', 'section-intro');
  section.style.setProperty('--tone', group.tone);
  const backdrop = element('div', 'backdrop');
  const kicker = element('div', 'series', index ? 'Latihan Logaritma' : 'Matematika SMA');
  const heading = element('h1', 'headline', group.heading);
  const card = element('div', 'card');
  card.append(element('h2', '', group.prompt));
  const presenter = element('div', 'presenter');
  const image = element('img', '');
  image.src = '../../../assets/presenter-azzam.png';
  image.alt = 'Azzam';
  presenter.append(image);
  if (thumbnail) {
    const formula = element('div', 'math');
    katex.render('2^{\\,?}=8', formula, { throwOnError: true });
    card.append(formula);
  } else {
    card.append(element('p', '', group.summary));
    const ns = 'http://www.w3.org/2000/svg';
    const svg = document.createElementNS(ns, 'svg');
    svg.setAttribute('class', 'underline');
    svg.setAttribute('viewBox', '0 0 175 18');
    const path = document.createElementNS(ns, 'path');
    path.setAttribute('d', 'M 8 12 Q 50 5 91 10 T 166 8');
    svg.append(path);
    card.append(svg);
  }
  section.append(backdrop, kicker, heading, presenter, card);
  return { section, heading, card };
}

async function initialize() {
  const response = await fetch('kompilasi.json');
  if (!response.ok) throw new Error('Data kompilasi tidak tersedia.');
  const groups = await response.json();
  const thumbnail = main.classList.contains('thumbnail');
  const selected = thumbnail ? groups.slice(0, 1) : groups;
  const frames = thumbnail ? fps : groups.reduce((sum, group) => sum + group.durationFrames, 0);
  const M = Motion.film({ fps, duration: frames / fps, width: +main.dataset.width, height: +main.dataset.height });
  let start = 0;
  selected.forEach((group, index) => {
    const item = createCard(group, index, thumbnail);
    main.append(item.section);
    if (!thumbnail) {
      const end = start + group.durationFrames;
      M.show(item.section, start, end);
      M.enter(item.heading, { at: start, frames: 10, from: { y: 14, opacity: .25 } });
      M.enter(item.card, { at: start, frames: 12, from: { y: 20, opacity: .3 } });
      const line = item.card.querySelector('path');
      const length = line.getTotalLength();
      line.style.strokeDasharray = length;
      M.kf(line, 'strokeDashoffset', [[0, length], [start + 17, length], [start + 33, 0]]);
      start = end;
    }
  });
  await document.fonts.ready;
  M.seek(0);
}
window.__ready = initialize();
