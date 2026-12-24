/* Calculadora de metros cúbicos de mudanza. Todo se calcula en el navegador: no se envía nada. */
(function () {
  "use strict";
  var form = document.getElementById("calc-m3");
  if (!form) return;
  var campos = form.querySelectorAll("input[data-m3]");
  var salidaTotal = document.getElementById("calc-total");
  var salidaMargen = document.getElementById("calc-margen");
  var salidaVehiculo = document.getElementById("calc-vehiculo");
  var salidaBultos = document.getElementById("calc-bultos");
  var resumen = document.getElementById("calc-resumen");
  var VEHICULOS = JSON.parse(form.getAttribute("data-vehiculos"));
  var TXT = JSON.parse(form.getAttribute("data-textos") || "{}");
  var T = function (k, d) { return TXT[k] || d; };

  function num(v) { var n = parseFloat(String(v).replace(",", ".")); return isFinite(n) && n > 0 ? n : 0; }
  function fmt(n) { return n.toFixed(1).replace(".", ","); }

  function calcular() {
    var total = 0, bultos = 0, lineas = [];
    campos.forEach(function (c) {
      var cant = num(c.value);
      if (!cant) return;
      var m3 = cant * num(c.getAttribute("data-m3"));
      total += m3; bultos += cant;
      lineas.push(cant + " × " + c.getAttribute("data-nombre") + " = " + fmt(m3) + " m³");
    });
    var conMargen = total * 1.1;
    var vehiculo = VEHICULOS[VEHICULOS.length - 1][1];
    for (var i = 0; i < VEHICULOS.length; i++) { if (conMargen <= VEHICULOS[i][0]) { vehiculo = VEHICULOS[i][1]; break; } }
    salidaTotal.textContent = fmt(total) + " m³";
    salidaMargen.textContent = fmt(conMargen) + " m³";
    salidaVehiculo.textContent = total ? vehiculo : "—";
    salidaBultos.textContent = String(bultos);
    resumen.value = lineas.length ? lineas.join("\n") + "\n\n" + T("total", "Total") + ": " + fmt(total) + " m³ · " + T("marge", "Con margen del 10 %") + ": " + fmt(conMargen) + " m³ · " + vehiculo : "";
  }

  form.addEventListener("input", calcular);
  form.addEventListener("click", function (e) {
    var b = e.target.closest("button[data-paso]");
    if (!b) return;
    e.preventDefault();
    var input = document.getElementById(b.getAttribute("aria-controls"));
    input.value = Math.max(0, num(input.value) + Number(b.getAttribute("data-paso")));
    calcular();
  });
  form.addEventListener("reset", function () { setTimeout(calcular, 0); });

  var copiar = document.getElementById("calc-copiar");
  if (copiar) copiar.addEventListener("click", function () {
    if (!resumen.value) return;
    var hecho = function () { copiar.textContent = T("copiat", "Copiado"); setTimeout(function () { copiar.textContent = T("copiar", "Copiar inventario"); }, 1800); };
    if (navigator.clipboard) navigator.clipboard.writeText(resumen.value).then(hecho, function () { resumen.select(); document.execCommand("copy"); hecho(); });
    else { resumen.select(); document.execCommand("copy"); hecho(); }
  });

  // Atajos: piso de N habitaciones (rellena un inventario típico que luego se ajusta)
  form.querySelectorAll("button[data-plantilla]").forEach(function (b) {
    b.addEventListener("click", function (e) {
      e.preventDefault();
      var plantilla = JSON.parse(b.getAttribute("data-plantilla"));
      campos.forEach(function (c) { c.value = plantilla[c.name] || 0; });
      calcular();
      document.getElementById("calc-resultado").scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
  });
  calcular();
})();
