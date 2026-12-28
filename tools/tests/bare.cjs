// Every temple has its full guide now, but the app can still show a short entry, and the next areas will bring new ones.
// So that this page stays tested, Perur plays a short entry here, as it was until December 2026. A real one goes first.
module.exports = T => {
  if (T.temples.some(t => !t.guide)) return T;
  const V = JSON.parse(JSON.stringify(T)), t = V.temples.find(t => t.id === 'perur');
  delete t.guide; t.src = ['wiki', ['Perur Pateeswarar Temple, Incredible India', 'https://www.incredibleindia.gov.in/en/tamil-nadu/coimbatore/perur-pateeswarar-temple', 'gov']];
  V.ties = { ...V.ties, [t.id]: ['chidambaram', 'palani'] }; for (const e of V.events) if (e.t === t.id) delete e.r;
  return V;
};
