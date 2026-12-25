"""Crea descargas/plantilla-presupuesto-mudanza.xlsx. Uso: python3 _fuente/plantilla_excel.py (necesita openpyxl)."""
import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).parent))
from guias import CATALOGO  # noqa: E402

NARANJA, GRIS, ENTRADA = "C2410C", "F6F3EE", "FFF7ED"
linea = Side(style="thin", color="E7E1D8")
wb = Workbook()
p, inv = wb.active, wb.create_sheet("Inventario m³")
p.title = "Presupuesto"
EUR, CANT = '#,##0.00 "€"', "#,##0.##"


def pon(h, c, v, negrita=False, color=None, fondo=None, formato=None, tam=11, alinea=None):
    x = h[c]
    x.value = v
    x.font = Font(name="Arial", size=tam, bold=negrita, color=color or "1F1D1A")
    if fondo:
        x.fill = PatternFill("solid", fgColor=fondo)
    if formato:
        x.number_format = formato
    x.alignment = Alignment(horizontal=alinea, vertical="center", wrap_text=True)
    return x


# ---- Inventario
pon(inv, "A1", "Inventario y volumen de la mudanza", True, NARANJA, tam=16)
pon(inv, "A2", "Escribe las unidades en la columna C. Los volúmenes son medias orientativas: cámbialos si mides el mueble.")
inv.merge_cells("A2:D2")
for c, t in zip("ABCD", ["Mueble o bulto", "m³ por unidad", "Unidades", "Total m³"]):
    pon(inv, f"{c}4", t, True, "FFFFFF", NARANJA)
f = 5
grupos = CATALOGO.items() if isinstance(CATALOGO, dict) else CATALOGO
for g in grupos:
    nombre, muebles = g[0], g[1]
    pon(inv, f"A{f}", nombre, True, fondo=GRIS)
    for c in "BCD":
        inv[f"{c}{f}"].fill = PatternFill("solid", fgColor=GRIS)
    f += 1
    for m in muebles:
        n, v = (m[-2], m[-1]) if not isinstance(m, dict) else (m["nombre"], m["m3"])
        pon(inv, f"A{f}", n)
        pon(inv, f"B{f}", v, formato="0.00")
        pon(inv, f"C{f}", None, fondo=ENTRADA)
        pon(inv, f"D{f}", f"=B{f}*C{f}", formato="0.00")
        f += 1
ult = f - 1
pon(inv, f"A{f+1}", "Volumen total", True); pon(inv, f"D{f+1}", f"=SUM(D5:D{ult})", True, formato="0.0")
pon(inv, f"A{f+2}", "Margen de carga"); pon(inv, f"C{f+2}", 0.1, fondo=ENTRADA, formato="0%")
pon(inv, f"A{f+3}", "Volumen con margen", True, NARANJA); pon(inv, f"D{f+3}", f"=D{f+1}*(1+C{f+2})", True, NARANJA, formato="0.0")
VOL = f"'Inventario m³'!D{f+3}"
for c, w in zip("ABCD", [44, 15, 12, 13]):
    inv.column_dimensions[c].width = w
inv.freeze_panes = "A5"

# ---- Presupuesto
for c, w in zip("ABCD", [50, 13, 16, 17]):
    p.column_dimensions[c].width = w
pon(p, "A1", "PRESUPUESTO DE MUDANZA", True, NARANJA, tam=18)
pon(p, "A2", "Nombre de tu empresa · NIF · Dirección · Teléfono · Email", fondo=ENTRADA)
pon(p, "C1", "Nº", True, alinea="right"); pon(p, "D1", "2027-0001", fondo=ENTRADA)
pon(p, "C2", "Fecha", True, alinea="right"); pon(p, "D2", None, fondo=ENTRADA, formato="dd/mm/yyyy")
pon(p, "C3", "Válido hasta", True, alinea="right"); pon(p, "D3", '=IF(D2="","",D2+15)', formato="dd/mm/yyyy")
datos = ["Cliente · teléfono · email", "Origen: dirección · planta · ascensor sí/no", "Destino: dirección · planta · ascensor sí/no", "Fecha de carga · fecha de entrega"]
for i, t in enumerate(datos):
    pon(p, f"A{5+i}", t, True)
    p.merge_cells(f"B{5+i}:D{5+i}"); pon(p, f"B{5+i}", None, fondo=ENTRADA)
pon(p, "A9", "Volumen con margen (m³), sale de la hoja «Inventario m³»", True); pon(p, "B9", f"={VOL}", True, NARANJA, formato="0.0")
for c, t in zip("ABCD", ["Partida", "Cantidad", "Precio unidad", "Importe"]):
    pon(p, f"{c}11", t, True, "FFFFFF", NARANJA)
partidas = ["Transporte (vehículo, km y peajes)", "Mano de obra: horas totales (operarios × horas)", "Recargo por plantas sin ascensor", "Cajas de embalaje", "Otros materiales (film, mantas, cinta)", "Desmontaje y montaje de muebles (horas)", "Elevador exterior", "Guardamuebles (meses)", "Seguro por valor declarado", "Otros"]
for i, t in enumerate(partidas):
    r = 12 + i
    pon(p, f"A{r}", t)
    pon(p, f"B{r}", None, fondo=ENTRADA, formato=CANT); pon(p, f"C{r}", None, fondo=ENTRADA, formato=EUR)
    pon(p, f"D{r}", f"=ROUND(B{r}*C{r},2)", formato=EUR)
    for c in "ABCD":
        p[f"{c}{r}"].border = Border(bottom=linea)
u = 11 + len(partidas)
pon(p, f"A{u+1}", "Descuento"); pon(p, f"C{u+1}", 0, fondo=ENTRADA, formato="0%"); pon(p, f"D{u+1}", f"=-ROUND(SUM(D12:D{u})*C{u+1},2)", formato=EUR)
pon(p, f"A{u+2}", "Base imponible", True); pon(p, f"D{u+2}", f"=SUM(D12:D{u+1})", True, formato=EUR)
pon(p, f"A{u+3}", "IVA"); pon(p, f"C{u+3}", 0.21, fondo=ENTRADA, formato="0%"); pon(p, f"D{u+3}", f"=ROUND(D{u+2}*C{u+3},2)", formato=EUR)
for c in "ABCD":
    pon(p, f"{c}{u+4}", None, True, "FFFFFF", NARANJA)
pon(p, f"A{u+4}", "TOTAL", True, "FFFFFF", NARANJA, tam=14); pon(p, f"D{u+4}", f"=D{u+2}+D{u+3}", True, "FFFFFF", NARANJA, EUR, 14)
pon(p, f"A{u+5}", "Señal al aceptar"); pon(p, f"C{u+5}", 0.3, fondo=ENTRADA, formato="0%"); pon(p, f"D{u+5}", f"=ROUND(D{u+4}*C{u+5},2)", formato=EUR)
pon(p, f"A{u+6}", "Resto el día de la entrega"); pon(p, f"D{u+6}", f"=D{u+4}-D{u+5}", formato=EUR)
r = u + 8
for t in ["Forma de pago e IBAN:", "No incluye: embalaje del contenido de armarios y cajones (salvo que se indique), permisos no indicados.", "No se transportan dinero, joyas ni documentos. Cambios de fecha y cancelación:", "Conforme del cliente (nombre, firma y fecha):"]:
    p.merge_cells(f"A{r}:D{r}"); pon(p, f"A{r}", t); p.row_dimensions[r].height = 32; r += 1
p.merge_cells(f"A{r+1}:D{r+1}")
pon(p, f"A{r+1}", "Plantilla gratuita de mudanzas.presupuesta.net · Rellena solo las casillas de color. Revisa el tipo de IVA y las condiciones con tu asesoría.", color="6B655D", tam=9)
p.row_dimensions[r+1].height = 26
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="1", showErrorMessage=True, error="Escribe un porcentaje entre 0 % y 100 %")
p.add_data_validation(dv)
for c in (f"C{u+1}", f"C{u+3}", f"C{u+5}"):
    dv.add(c)
for h in (p, inv):
    h.sheet_view.showGridLines = False
    h.page_setup.paperSize = 9; h.page_setup.fitToWidth = 1; h.page_setup.fitToHeight = 0
    h.sheet_properties.pageSetUpPr.fitToPage = True
destino = Path(__file__).parent.parent / "descargas"
destino.mkdir(exist_ok=True)
wb.properties.creator = "Presupuesta Mudanzas"; wb.properties.title = "Plantilla de presupuesto de mudanza"
wb.save(destino / "plantilla-presupuesto-mudanza.xlsx")
print("Plantilla creada")
