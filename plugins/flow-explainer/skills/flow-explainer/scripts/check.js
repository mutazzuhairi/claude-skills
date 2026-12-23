// Paste into the browser tool as a function. Run at 360 px and at desktop width. `bad` must be empty.
async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms)), q = s => document.querySelector(s), bad = [], seen = [];
  const look = async place => {
    await wait(80);
    const img = q('#card img');
    await img.decode().catch(() => bad.push(place + ': broken picture'));
    if (document.documentElement.scrollWidth > innerWidth) bad.push(place + ': the page scrolls sideways');
    if (/undefined|\[object/.test(q('#card').innerText)) bad.push(place + ': missing text');
    if (!q('.where').innerText.trim()) bad.push(place + ': no location');
    seen.push(place + ': ' + q('#card h2').innerText + ' | ' + q('.where').innerText.replace(/\n/g, ' '));
  };
  const steps = document.querySelectorAll('#jobs button').length;
  for (let j = 0; j < steps; j++) {
    document.querySelectorAll('#jobs button')[j].click();
    await look(`step ${j + 1}`);
    while (!q('#act-0')) { q('#next').click(); await look(`step ${j + 1}, next stop`); }
    const n = document.querySelectorAll('[id^=act-]').length;
    for (let a = 0; a < n; a++) { q('#act-' + a).click(); await look(`step ${j + 1}, outcome ${a + 1}`); q('#again').click(); await wait(30); }
  }
  q('#zoom').click(); if (!q('#big').open) bad.push('enlarge does not open');
  q('#shut').click(); if (q('#big').open) bad.push('enlarge does not close');
  document.querySelector('#jobs button').click();
  return { width: innerWidth, screens: seen.length, bad, seen };
}
