'use strict';
for (const element of document.querySelectorAll('[data-tex]')) {
  katex.render(element.dataset.tex, element, { throwOnError: true });
}
window.__seek = () => {};
