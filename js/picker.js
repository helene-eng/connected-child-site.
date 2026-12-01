/* Home page: "What's happening at your house today?" picker. Data: js/moments-data.js */
(function () {
  const M = window.CC_MOMENTS || [];
  const chips = document.getElementById('pick-chips');
  const card = document.getElementById('pick-card');
  const surprise = document.getElementById('pick-surprise');
  if (!chips || !card || !M.length) return;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  let current = -1;

  M.forEach((m, i) => {
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'pick-chip'; b.setAttribute('role', 'tab');
    b.style.setProperty('--c', 'var(--' + m.acts[0].w + ')');
    b.textContent = m.chip;
    b.addEventListener('click', () => show(i, true));
    chips.appendChild(b);
  });

  function show(i, user) {
    if (i === current) return;
    current = i;
    const m = M[i];
    [...chips.children].forEach((c, k) => c.setAttribute('aria-selected', k === i ? 'true' : 'false'));
    const tries = m.acts.map(a =>
      `<a class="pick-try" href="${a.u}" style="--c:var(--${a.w})"><span class="pick-play" aria-hidden="true">▸</span>${esc(a.t)}</a>`).join('');
    card.innerHTML =
      `<div class="pick-art">${m.img ? `<img src="${m.img}" alt="${esc(m.alt)}" loading="lazy">` : ''}</div>
       <div class="pick-body">
         <h2>${esc(m.title)}</h2>
         <p>${esc(m.line)}</p>
         <span class="pick-k">Try this</span>${tries}
         <span class="pick-k">Why it works</span>
         <a class="pick-why" href="${m.sci.u}">${esc(m.sci.t)} →</a>
       </div>`;
    card.classList.remove('in'); void card.offsetWidth; card.classList.add('in');
    if (user) chips.children[i].scrollIntoView({block: 'nearest', inline: 'center', behavior: 'smooth'});
  }

  surprise.addEventListener('click', () => {
    let i; do { i = Math.floor(Math.random() * M.length); } while (i === current && M.length > 1);
    show(i, true);
  });

  show(0, false);
})();
