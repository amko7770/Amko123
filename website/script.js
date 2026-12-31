// Preise und Sorten hier ändern: "kilo" ist der Preis pro Kilogramm in Euro.
const SORTEN = [
  { id: "sonne", name: "Sonnenblumenkerne", kilo: 15, start: 300, text: "Gestreift, in der Schale. Zum Knacken für lange Abende." },
  { id: "pistazie", name: "Pistazien", kilo: 50, start: 250, text: "Große Kerne in heller, offener Schale." },
  { id: "antep", name: "Antep-Pistazien", kilo: 70, start: 200, text: "Die schmale Sorte aus Gaziantep: kleiner, grüner, kräftiger im Geschmack." },
  { id: "cashew", name: "Cashewkerne", kilo: 20, start: 150, text: "Ganze Kerne, mild und buttrig." },
];
const MAX = 1000, SCHRITT = 50;

const euro = (n) => n.toLocaleString("de-DE", { style: "currency", currency: "EUR" });
const euroKurz = (n) => (Number.isInteger(n) ? `${n} €` : euro(n));
const gewicht = (g) => (g >= 1000 ? `${(g / 1000).toLocaleString("de-DE", { maximumFractionDigits: 2 })} kg` : `${g} g`);
const $ = (id) => document.getElementById(id);
const menge = Object.fromEntries(SORTEN.map((s) => [s.id, s.start]));

$("regal").innerHTML = SORTEN.map((s) => `
  <article class="fach fach-${s.id}">
    <div class="fach-text">
      <h3>${s.name}</h3>
      <p class="preis"><strong>${euroKurz(s.kilo)}</strong> pro kg</p>
      <p>${s.text}</p>
      <button class="knopf" type="button" data-plus="${s.id}">100 g auf die Waage</button>
      <p class="fach-status" data-status="${s.id}" role="status"></p>
    </div>
    <img src="assets/${s.id}.webp" width="900" height="900" loading="lazy" alt="Ein Haufen ${s.name}">
  </article>`).join("");

$("regler").innerHTML = SORTEN.map((s) => `
  <div class="zeile">
    <label for="r-${s.id}">${s.name}</label>
    <output id="o-${s.id}" for="r-${s.id}"></output>
    <button type="button" data-id="${s.id}" data-d="-1" aria-label="${s.name}: ${SCHRITT} g weniger">−</button>
    <input type="range" id="r-${s.id}" min="0" max="${MAX}" step="${SCHRITT}">
    <button type="button" data-id="${s.id}" data-d="1" aria-label="${s.name}: ${SCHRITT} g mehr">+</button>
  </div>`).join("");

// Feste Pseudo-Zufallszahlen, damit Nüsse beim Ändern nicht umherspringen.
const zufall = (n) => { const x = Math.sin(n * 127.1 + 31.7) * 43758.5453; return x - Math.floor(x); };

// Jede Nuss auf der Schale steht für 25 g. Plätze füllen sich von unten nach oben.
const PLAETZE = [];
for (let reihe = 0, breite = 17; breite > 0; reihe++, breite -= 1)
  for (let i = 0; i < breite; i++) PLAETZE.push({ reihe, x: i - (breite - 1) / 2 });
PLAETZE.sort((a, b) => (a.reihe * 2.4 + Math.abs(a.x)) - (b.reihe * 2.4 + Math.abs(b.x)));

function zeichneHaufen() {
  const box = $("haufen"), rest = SORTEN.map((s) => ({ id: s.id, n: menge[s.id] / 25, ges: menge[s.id] / 25 })).filter((r) => r.n);
  const folge = [];
  while (rest.some((r) => r.n > 0)) {
    rest.sort((a, b) => b.n / b.ges - a.n / a.ges);
    folge.push(rest[0].id); rest[0].n--;
  }
  folge.length = Math.min(folge.length, PLAETZE.length);
  while (box.children.length > folge.length) box.lastChild.remove();
  folge.forEach((id, i) => {
    let img = box.children[i];
    if (!img) {
      img = new Image(); img.alt = "";
      const p = PLAETZE[i];
      img.style.setProperty("--x", p.x + (zufall(i) - .5) * .5);
      img.style.setProperty("--y", p.reihe + (zufall(i + 500) - .5) * .3);
      img.style.setProperty("--r", `${Math.round(zufall(i + 900) * 360)}deg`);
      box.append(img);
    }
    const src = `assets/eins_${id}.webp`;
    if (img.getAttribute("src") !== src) img.src = src;
  });
}

function zeige() {
  let g = 0, cent = 0;
  for (const s of SORTEN) {
    const m = menge[s.id], c = Math.round(s.kilo * m / 10), r = $(`r-${s.id}`);
    g += m; cent += c;
    r.value = m; r.style.setProperty("--voll", `${m / MAX * 100}%`);
    r.setAttribute("aria-valuetext", `${gewicht(m)}, ${euro(c / 100)}`);
    $(`o-${s.id}`).textContent = m ? `${gewicht(m)}, ${euro(c / 100)}` : "0 g";
    document.querySelector(`[data-id="${s.id}"][data-d="-1"]`).disabled = m === 0;
    document.querySelector(`[data-id="${s.id}"][data-d="1"]`).disabled = m === MAX;
  }
  $("gewicht").textContent = gewicht(g);
  $("preis").textContent = euro(cent / 100);
  $("kopieren").disabled = $("leeren").disabled = g === 0;
  zeichneHaufen();
}
function setze(id, m) { menge[id] = Math.max(0, Math.min(MAX, m)); $("meldung").textContent = ""; zeige(); }

$("regler").addEventListener("input", (e) => setze(e.target.id.slice(2), +e.target.value));
$("regler").addEventListener("click", (e) => {
  const b = e.target.closest("button");
  if (b) setze(b.dataset.id, menge[b.dataset.id] + b.dataset.d * SCHRITT);
});
$("regal").addEventListener("click", (e) => {
  const id = e.target.closest("[data-plus]")?.dataset.plus;
  if (!id) return;
  const voll = menge[id] === MAX;
  setze(id, menge[id] + 100);
  document.querySelector(`[data-status="${id}"]`).textContent = voll ? "Mehr als 1 kg? Frag im Laden nach." : `${gewicht(menge[id])} auf der Waage`;
});
$("leeren").addEventListener("click", () => {
  for (const id in menge) menge[id] = 0;
  document.querySelectorAll("[data-status]").forEach((p) => (p.textContent = ""));
  zeige();
  $("meldung").textContent = "Die Waage ist leer.";
});
$("kopieren").addEventListener("click", async () => {
  const text = ["Einkaufszettel für Muşkara",
    ...SORTEN.filter((s) => menge[s.id]).map((s) => `${gewicht(menge[s.id])} ${s.name}: ${euro(s.kilo * menge[s.id] / 1000)}`),
    `Zusammen: ${$("gewicht").textContent}, ${$("preis").textContent}`].join("\n");
  try {
    await navigator.clipboard.writeText(text);
    $("meldung").textContent = "Einkaufszettel kopiert. Zeig ihn einfach im Laden.";
  } catch {
    $("meldung").textContent = "Kopieren ist hier gesperrt. Mach stattdessen einen Screenshot der Waage.";
  }
});
zeige();
