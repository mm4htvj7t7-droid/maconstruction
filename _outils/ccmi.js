/* Vérificateur d'appels de fonds CCMI : plafonds cumulés de l'article R231-7 du CCH. Aucun envoi de données : tout reste dans le navigateur. */
(function () {
  var ETAPES = [
    { id: "ouverture", nom: "Ouverture du chantier (dépôt de garantie éventuel compris)", pct: 15 },
    { id: "fondations", nom: "Achèvement des fondations", pct: 25 },
    { id: "murs", nom: "Achèvement des murs", pct: 40 },
    { id: "hors-eau", nom: "Mise hors d’eau (toiture posée)", pct: 60 },
    { id: "hors-air", nom: "Achèvement des cloisons et mise hors d’air", pct: 75 },
    { id: "equipements", nom: "Achèvement des travaux d’équipement, de plomberie, de menuiserie, de chauffage et de revêtements extérieurs", pct: 95 }
  ];
  function calculer(prixCents, etapeId, verseCents) {
    var e = ETAPES.filter(function (x) { return x.id === etapeId; })[0];
    if (!e || !(prixCents > 0) || !(verseCents >= 0)) { return null; }
    var plafond = Math.round(prixCents * e.pct / 100);
    return { pct: e.pct, plafond: plafond, reste: plafond - verseCents, depasse: verseCents > plafond,
             consigne: Math.round(prixCents * 5 / 100), solde: prixCents - verseCents };
  }
  if (typeof module !== "undefined") { module.exports = { calculer: calculer, ETAPES: ETAPES }; }
  if (typeof document === "undefined") { return; }
  var euro = new Intl.NumberFormat("fr-FR", { style: "currency", currency: "EUR" });
  function cents(s) {
    var v = parseFloat(String(s).replace(/\s/g, "").replace(",", "."));
    return isFinite(v) ? Math.round(v * 100) : NaN;
  }
  var f = document.getElementById("ccmi-form");
  if (!f) { return; }
  var sel = document.getElementById("ccmi-etape");
  ETAPES.forEach(function (e) {
    var o = document.createElement("option");
    o.value = e.id; o.textContent = e.nom + " — " + e.pct + " %";
    sel.appendChild(o);
  });
  var sortie = document.getElementById("ccmi-resultat");
  function maj() {
    var prix = cents(document.getElementById("ccmi-prix").value);
    var verse = cents(document.getElementById("ccmi-verse").value || "0");
    var r = calculer(prix, sel.value, verse);
    if (!r) { sortie.textContent = "Indiquez le prix du contrat et la somme déjà versée (positifs)."; return; }
    var t = "À cette étape, le total des sommes appelées ne peut pas dépasser " + r.pct + " % du prix, soit " +
      euro.format(r.plafond / 100) + ". ";
    if (r.depasse) {
      t += "Vous avez déjà versé " + euro.format(verse / 100) + " : c’est " + euro.format(-r.reste / 100) +
        " de plus que le plafond légal. Demandez des explications écrites au constructeur avant de payer la suite.";
    } else {
      t += "Vous avez déjà versé " + euro.format(verse / 100) + " : il peut encore vous demander au plus " +
        euro.format(r.reste / 100) + " à cette étape.";
    }
    t += " Rappel : s’il reste des réserves à la réception, vous pouvez consigner jusqu’à 5 % du prix (" +
      euro.format(r.consigne / 100) + ").";
    sortie.textContent = t;
  }
  f.addEventListener("input", maj);
  f.addEventListener("submit", function (ev) { ev.preventDefault(); maj(); });
  maj();
})();
