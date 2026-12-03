/* Tableau de suivi du budget travaux par lot. Aucun envoi de données : tout reste dans le navigateur.
   L'utilisateur saisit ses propres montants ; l'outil ne propose aucun prix. */
(function () {
  function calculer(lots) {
    var t = { budget: 0, devis: 0, paye: 0, reste: 0, ecart: 0 };
    var lignes = lots.map(function (l) {
      var budget = Math.max(0, l.budget || 0), devis = Math.max(0, l.devis || 0), paye = Math.max(0, l.paye || 0);
      var r = { nom: l.nom, budget: budget, devis: devis, paye: paye,
                reste: devis - paye, ecart: devis > 0 ? devis - budget : 0, trop_paye: paye > devis && devis > 0 };
      t.budget += budget; t.devis += devis; t.paye += paye; t.reste += r.reste; t.ecart += r.ecart;
      return r;
    });
    return { lignes: lignes, total: t };
  }
  if (typeof module !== "undefined") { module.exports = { calculer: calculer }; }
  if (typeof document === "undefined") { return; }
  var NOMS = ["Terrassement et fondations", "Gros œuvre (murs, dalle)", "Charpente et couverture", "Menuiseries (fenêtres, portes)",
    "Plomberie et sanitaires", "Électricité", "Isolation et cloisons", "Chauffage et ventilation", "Revêtements de sols et murs",
    "Peinture", "Extérieurs (terrasse, clôture)", "Imprévus"];
  var euro = new Intl.NumberFormat("fr-FR", { style: "currency", currency: "EUR" });
  var corps = document.getElementById("budget-lignes");
  if (!corps) { return; }
  function cents(s) {
    var v = parseFloat(String(s).replace(/\s/g, "").replace(",", "."));
    return isFinite(v) ? Math.round(v * 100) : 0;
  }
  function champ(classe, etiquette) {
    var i = document.createElement("input");
    i.type = "text"; i.inputMode = "decimal"; i.className = classe; i.autocomplete = "off";
    i.setAttribute("aria-label", etiquette); return i;
  }
  function ajouter(nom) {
    var tr = document.createElement("tr");
    var td = document.createElement("td");
    var n = document.createElement("input");
    n.type = "text"; n.className = "b-nom"; n.value = nom; n.setAttribute("aria-label", "Nom du lot"); n.autocomplete = "off";
    td.appendChild(n); tr.appendChild(td);
    [["b-budget", "Budget prévu"], ["b-devis", "Devis signé"], ["b-paye", "Déjà payé"]].forEach(function (c) {
      var d = document.createElement("td"); d.appendChild(champ(c[0], c[1] + " (€)")); tr.appendChild(d);
    });
    ["b-reste", "b-ecart"].forEach(function (c) { var d = document.createElement("td"); d.className = c; tr.appendChild(d); });
    corps.appendChild(tr);
  }
  function lire() {
    return Array.prototype.map.call(corps.querySelectorAll("tr"), function (tr) {
      return { nom: tr.querySelector(".b-nom").value, budget: cents(tr.querySelector(".b-budget").value),
               devis: cents(tr.querySelector(".b-devis").value), paye: cents(tr.querySelector(".b-paye").value) };
    });
  }
  var dernier = null;
  function maj() {
    var r = calculer(lire());
    dernier = r;
    Array.prototype.forEach.call(corps.querySelectorAll("tr"), function (tr, i) {
      var l = r.lignes[i];
      tr.querySelector(".b-reste").textContent = euro.format(l.reste / 100);
      var e = tr.querySelector(".b-ecart");
      e.textContent = l.devis > 0 ? (l.ecart > 0 ? "+" : "") + euro.format(l.ecart / 100) : "—";
      tr.classList.toggle("alerte", l.ecart > 0 || l.trop_paye);
    });
    var t = r.total;
    document.getElementById("t-budget").textContent = euro.format(t.budget / 100);
    document.getElementById("t-devis").textContent = euro.format(t.devis / 100);
    document.getElementById("t-paye").textContent = euro.format(t.paye / 100);
    document.getElementById("t-reste").textContent = euro.format(t.reste / 100);
    document.getElementById("t-ecart").textContent = (t.ecart > 0 ? "+" : "") + euro.format(t.ecart / 100);
    var m = document.getElementById("budget-message");
    if (t.budget === 0 && t.devis === 0) { m.textContent = "Saisissez vos montants : les totaux se calculent seuls."; return; }
    var txt = "Devis signés : " + euro.format(t.devis / 100) + " pour un budget prévu de " + euro.format(t.budget / 100) + ". ";
    txt += t.ecart > 0 ? "Les lots avec devis dépassent leur budget de " + euro.format(t.ecart / 100) + "."
      : t.ecart < 0 ? "Les lots avec devis restent " + euro.format(-t.ecart / 100) + " sous leur budget."
      : "Les lots avec devis respectent leur budget.";
    var trop = r.lignes.filter(function (l) { return l.trop_paye; }).length;
    if (trop) { txt += " Attention : " + trop + " lot(s) payé(s) au-delà du devis, vérifiez les factures."; }
    m.textContent = txt;
  }
  function csv() {
    if (!dernier) { maj(); }
    var f = function (c) { return String(c / 100).replace(".", ","); };
    var q = function (s) { return '"' + String(s).replace(/"/g, '""') + '"'; };
    var l = ["Lot;Budget prévu (€);Devis signé (€);Déjà payé (€);Reste à payer (€);Écart devis - budget (€)"];
    dernier.lignes.forEach(function (x) { l.push([q(x.nom), f(x.budget), f(x.devis), f(x.paye), f(x.reste), f(x.ecart)].join(";")); });
    var t = dernier.total;
    l.push([q("TOTAL"), f(t.budget), f(t.devis), f(t.paye), f(t.reste), f(t.ecart)].join(";"));
    return "﻿" + l.join("\r\n");
  }
  NOMS.forEach(ajouter);
  document.getElementById("budget-ajout").addEventListener("click", function () { ajouter("Nouveau lot"); maj(); });
  document.getElementById("budget-csv").addEventListener("click", function () {
    var b = new Blob([csv()], { type: "text/csv;charset=utf-8" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(b); a.download = "budget-travaux-par-lot.csv";
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
  });
  document.getElementById("budget-form").addEventListener("input", maj);
  document.getElementById("budget-form").addEventListener("submit", function (e) { e.preventDefault(); });
  maj();
})();
