// Preise und Sorten hier ändern: "kilo" ist der Preis pro Kilogramm in Euro.
const SORTEN = [
  { id: "pistazie", name: "Pistazien", gruppe: "pistazien", kilo: 50, text: "Große Kerne in heller, offener Schale." },
  { id: "antep", name: "Antep-Pistazien", gruppe: "pistazien", kilo: 70, text: "Die schmale Sorte aus Gaziantep: kleiner, grüner und voller Geschmack." },
  { id: "cashew", name: "Cashewkerne", gruppe: "kerne", kilo: 20, text: "Ganze Kerne, mild und buttrig." },
  { id: "sonne", name: "Sonnenblumenkerne", gruppe: "kerne", kilo: 15, text: "Gestreift, in der Schale. Zum Knacken für lange Abende." },
];
const GROESSEN = [250, 500, 1000];
const TAB_TEXT = {
  alle: "Vier Sorten aus unserem Laden. Tipp auf eine Tüte und wähl deine Menge.",
  pistazien: "Zwei Sorten, zwei Charaktere: die große helle Pistazie und die schmale, kräftig grüne aus Antep.",
  kerne: "Cashewkerne zum Naschen und Sonnenblumenkerne zum Knacken.",
};

const $ = (id) => document.getElementById(id);
const euro = (n) => n.toLocaleString("de-DE", { style: "currency", currency: "EUR" });
const gewicht = (g) => (g >= 1000 ? `${(g / 1000).toLocaleString("de-DE")} kg` : `${g} g`);
const sorte = (id) => SORTEN.find((s) => s.id === id);
const preis = (id, g) => (sorte(id).kilo * g) / 1000;
const bild = (id) => `assets/tuete_${id}.webp`;

/* Produkte und Tabs */
$("karten").innerHTML = SORTEN.map((s) => `
  <article class="karte" data-gruppe="${s.gruppe}">
    <button type="button" data-produkt="${s.id}">
      <img src="${bild(s.id)}" width="960" height="1200" loading="lazy" alt="">
      <span class="k-name">${s.name}</span>
      <span class="k-preis">ab ${euro(preis(s.id, GROESSEN[0]))} <small>(${euro(s.kilo)}/kg)</small></span>
    </button>
  </article>`).join("");

function zeigeTab(name) {
  document.querySelectorAll("[data-tab]").forEach((t) => {
    const an = t.dataset.tab === name;
    t.setAttribute("aria-selected", an); t.tabIndex = an ? 0 : -1;
  });
  document.querySelectorAll(".karte").forEach((k) => (k.hidden = name !== "alle" && k.dataset.gruppe !== name));
  $("tab-text").textContent = TAB_TEXT[name];
  $("karten").setAttribute("aria-labelledby", `tab-${name}`);
}
$("tabs").addEventListener("click", (e) => { const t = e.target.closest("[data-tab]"); if (t) zeigeTab(t.dataset.tab); });
$("tabs").addEventListener("keydown", (e) => {
  const alle = [...$("tabs").children], d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
  if (!d) return;
  const t = alle[(alle.indexOf(document.activeElement) + d + alle.length) % alle.length];
  t.focus(); zeigeTab(t.dataset.tab);
});

/* Warenkorb: { "pistazie-250": Anzahl } */
let korb = {};
try { korb = JSON.parse(localStorage.getItem("muskara-korb")) || {}; } catch { /* Speicher gesperrt: Korb gilt nur für diesen Besuch */ }
const zerlege = (k) => { const [id, g] = k.split("-"); return { id, g: +g }; };
for (const k in korb) { const { id, g } = zerlege(k); if (!sorte(id) || !GROESSEN.includes(g) || !(korb[k] > 0)) delete korb[k]; }

function zeigeKorb() {
  const keys = Object.keys(korb), stueck = keys.reduce((n, k) => n + korb[k], 0);
  $("k-liste").innerHTML = keys.map((k) => {
    const { id, g } = zerlege(k), n = sorte(id).name;
    return `<li><img src="${bild(id)}" width="96" height="120" alt="">
      <div><strong>${n}</strong><span>${gewicht(g)}</span>
      <div class="anzahl"><button type="button" data-k="${k}" data-d="-1" aria-label="${n}, ${gewicht(g)}: eine weniger">−</button><span>${korb[k]}</span><button type="button" data-k="${k}" data-d="1" aria-label="${n}, ${gewicht(g)}: eine mehr">+</button></div></div>
      <span class="posten">${euro(preis(id, g) * korb[k])}</span></li>`;
  }).join("");
  $("k-summe").textContent = euro(summe());
  $("k-leer").hidden = stueck > 0; $("k-fuss").hidden = stueck === 0;
  $("korb-zahl").hidden = stueck === 0; $("korb-zahl").textContent = stueck;
  $("korb-knopf").setAttribute("aria-label", `Warenkorb öffnen, ${stueck} ${stueck === 1 ? "Tüte" : "Tüten"}`);
  $("k-meldung").textContent = "";
}
const summe = () => Object.keys(korb).reduce((n, k) => { const { id, g } = zerlege(k); return n + preis(id, g) * korb[k]; }, 0);
function aendere(k, d) {
  korb[k] = (korb[k] || 0) + d;
  if (korb[k] <= 0) delete korb[k];
  try { localStorage.setItem("muskara-korb", JSON.stringify(korb)); } catch { /* siehe oben */ }
  zeigeKorb();
}
$("k-liste").addEventListener("click", (e) => {
  const b = e.target.closest("[data-k]"); if (!b) return;
  const { k, d } = b.dataset; aendere(k, +d);
  (document.querySelector(`[data-k="${k}"][data-d="${d}"]`) || $("korb").querySelector("[data-zu]")).focus();
});
$("korb-knopf").addEventListener("click", () => $("korb").showModal());
$("k-kopie").addEventListener("click", async () => {
  const text = ["Bestellung bei Muşkara", ...Object.keys(korb).map((k) => { const { id, g } = zerlege(k); return `${korb[k]} x ${gewicht(g)} ${sorte(id).name}: ${euro(preis(id, g) * korb[k])}`; }), `Zusammen: ${euro(summe())}`].join("\n");
  try { await navigator.clipboard.writeText(text); $("k-meldung").textContent = "Liste kopiert. Zeig sie einfach im Laden."; }
  catch { $("k-meldung").textContent = "Kopieren ist hier gesperrt. Mach stattdessen einen Screenshot."; }
});

/* Produktansicht */
let offen = null;
function zeigeDetailPreis() {
  $("d-preis").textContent = euro(preis(offen, +document.querySelector("[name=g]:checked").value));
}
function oeffne(id) {
  offen = id; const s = sorte(id);
  $("d-bild").src = bild(id); $("d-bild").alt = `Tüte mit ${s.name}`;
  $("d-name").textContent = s.name; $("d-text").textContent = s.text; $("d-kilo").textContent = `(${euro(s.kilo)}/kg)`;
  $("d-groessen").innerHTML = GROESSEN.map((g, i) => `<label><input type="radio" name="g" value="${g}"${i ? "" : " checked"}><span>${gewicht(g)}</span></label>`).join("");
  zeigeDetailPreis(); $("detail").showModal();
}
$("d-groessen").addEventListener("change", zeigeDetailPreis);
$("d-rein").addEventListener("click", () => {
  aendere(`${offen}-${document.querySelector("[name=g]:checked").value}`, 1);
  $("detail").close(); $("korb").showModal();
});

/* Menü, Dialoge, Sprungknöpfe */
function menue(auf) { $("menue").classList.toggle("auf", auf); $("menue-knopf").setAttribute("aria-expanded", auf); }
$("menue-knopf").addEventListener("click", () => menue(!$("menue").classList.contains("auf")));
document.addEventListener("click", (e) => {
  const p = e.target.closest("[data-produkt]"), z = e.target.closest("[data-zeige]");
  if (p) oeffne(p.dataset.produkt);
  if (z) zeigeTab(z.dataset.zeige);
  if (e.target.closest("[data-zu]") || e.target.matches("dialog")) e.target.closest("dialog").close();
  if (!e.target.closest("#menue-knopf")) menue(false);
});
document.addEventListener("keydown", (e) => { if (e.key === "Escape") menue(false); });

zeigeTab("alle");
zeigeKorb();
