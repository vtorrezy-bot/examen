import tkinter as tk
from tkinter import ttk, messagebox
import random
import math


# ------------------------------------------------------------ DATOS
class Partido:
    def __init__(self, jornada, local, visitante):
        self.jornada = jornada
        self.local = local
        self.visitante = visitante
        self.gl = 0
        self.gv = 0
        self.jugado = False      # cambia a True al guardar el resultado


equipos = []             # nombres de los equipos
partidos = []            # objetos Partido
ultimo = "Ninguno"       # texto del último resultado


# ------------------------------------------------------------ VENTANA
x = tk.Tk()
x.title("Fixture de Fútbol y Estadística de Torneo")
x.geometry("1100x700")
x.minsize(1020, 620)

barra = tk.Label(x, text="", anchor="w", relief="sunken")
barra.pack(side="bottom", fill="x")

# panel 1
pi = tk.LabelFrame(x, text="Inscripción y Fixture", width=300, height=600)
pi.pack(padx=10, pady=10, side="left", fill="y")
pi.pack_propagate(False)
pi.columnconfigure(0, weight=1)
pi.columnconfigure(1, weight=1)
pi.rowconfigure(4, weight=1)

tit1 = tk.Label(pi, text="Nombre del equipo:")
tit1.grid(row=0, column=0, columnspan=2, padx=12, pady=(16, 5), sticky="w")
ent1 = tk.Entry(pi)
ent1.grid(row=1, column=0, columnspan=2, padx=12, pady=(0, 12), sticky="ew")
bt1 = tk.Button(pi, text="Agregar equipo", bg="green", fg="white")
bt1.grid(row=2, column=0, padx=(12, 5), pady=5, sticky="ew")
bt2 = tk.Button(pi, text="Eliminar equipo", bg="red", fg="white")
bt2.grid(row=2, column=1, padx=(5, 12), pady=5, sticky="ew")
bt6 = tk.Button(pi, text="Cargar Ejemplo (6 Equipos)", bg="gray", fg="white")
bt6.grid(row=3, column=0, columnspan=2, padx=12, pady=5, sticky="ew")
lista = tk.Listbox(pi, width=30, height=10)
lista.grid(row=4, column=0, columnspan=2, padx=12, pady=10, sticky="nsew")
bt3 = tk.Button(pi, text="Generar Fixture (Todos contra Todos)", bg="blue", fg="white")
bt3.grid(row=5, column=0, columnspan=2, padx=12, pady=(5, 12), sticky="ew")

# panel 2
columnader = tk.Frame(x)
columnader.pack(padx=10, pady=10, side="left", fill="both", expand=True)
p2 = tk.LabelFrame(columnader, text="Fixture y registro de resultados")
p2.place(relx=0, rely=0, relwidth=1, relheight=0.5)
p2.columnconfigure(1, weight=1)
p2.columnconfigure(3, weight=1)
p2.rowconfigure(0, weight=1)

columnas = ("id", "jornada", "local", "visitante", "marcador", "estado")
tabla = ttk.Treeview(p2, columns=columnas, show="headings", height=5)
tabla.heading("id", text="ID")
tabla.heading("jornada", text="Jornada")
tabla.heading("local", text="Local")
tabla.heading("visitante", text="Visitante")
tabla.heading("marcador", text="Marcador")
tabla.heading("estado", text="Estado")
tabla.column("id", width=50, minwidth=40, anchor="center")
tabla.column("jornada", width=80, minwidth=65, anchor="center")
tabla.column("local", width=120, minwidth=90)
tabla.column("visitante", width=120, minwidth=90)
tabla.column("marcador", width=90, minwidth=75, anchor="center")
tabla.column("estado", width=100, minwidth=80)
tabla.grid(row=0, column=0, columnspan=4, padx=10, pady=(10, 5), sticky="nsew")

tit2 = tk.Label(p2, text="Gol Local:")
tit2.grid(row=1, column=0, padx=(10, 5), pady=4, sticky="w")
ent2 = tk.Entry(p2)
ent2.grid(row=1, column=1, padx=5, pady=4, sticky="ew")
tit3 = tk.Label(p2, text="Gol Visitante:")
tit3.grid(row=1, column=2, padx=(10, 5), pady=4, sticky="w")
ent3 = tk.Entry(p2)
ent3.grid(row=1, column=3, padx=(5, 10), pady=4, sticky="ew")
bt4 = tk.Button(p2, text="Guardar resultado", bg="blue", fg="white")
bt4.grid(row=2, column=0, columnspan=4, padx=10, pady=3, sticky="ew")
bt5 = tk.Button(p2, text="Simular partido", bg="blue", fg="white")
bt5.grid(row=3, column=0, columnspan=4, padx=10, pady=(3, 8), sticky="ew")

# panel 3
p3 = tk.LabelFrame(columnader, text="Tabla de posiciones y resumen estadístico")
p3.place(relx=0, rely=0.5, relwidth=1, relheight=0.5)
tabla2 = ttk.Notebook(p3)
tabla2.pack(fill="both", expand=True, padx=5, pady=5)

# pestaña 1
tab1 = tk.Frame(tabla2)
tabla2.add(tab1, text="Tabla de Posiciones y Rendimiento")
cols = ("pos", "equipo", "pj", "pg", "pe", "pp", "gf", "gc", "dg", "pts", "prom", "efi")
titulos = ("Pos", "Equipo", "PJ", "PG", "PE", "PP", "GF", "GC", "DG", "PTS", "Prom. GF", "Eficiencia %")
tpos = ttk.Treeview(tab1, columns=cols, show="headings")
for i in range(len(cols)):
    tpos.heading(cols[i], text=titulos[i])
    tpos.column(cols[i], width=45, minwidth=35, anchor="center")
tpos.column("equipo", width=120, minwidth=90, anchor="w")
tpos.column("prom", width=70)
tpos.column("efi", width=95)
tpos.pack(fill="both", expand=True)

# pestaña 2
tab2 = tk.Frame(tabla2)
tabla2.add(tab2, text="Estadísticas del Torneo")
nombres_stats = ["Partidos disputados / pendientes:", "Total de goles anotados:",
                 "Promedio de goles por partido:", "Desviación estándar muestral (s):",
                 "Equipo más goleador:", "Mejor arco (valla menos vencida):"]
textos_stats = []        # aquí guardamos las etiquetas que se actualizan
for i in range(len(nombres_stats)):
    titulo = tk.Label(tab2, text=nombres_stats[i], font=("Arial", 10, "bold"))
    titulo.grid(row=i, column=0, padx=15, pady=6, sticky="w")
    valor = tk.Label(tab2, text="-")
    valor.grid(row=i, column=1, padx=10, pady=6, sticky="w")
    textos_stats.append(valor)


# ------------------------------------------------------------ FUNCIONES
def calcular_tabla():
    """Devuelve una lista de diccionarios (uno por equipo) ya ordenada."""
    filas = []
    for nombre in equipos:
        filas.append({"Equipo": nombre, "PJ": 0, "PG": 0, "PE": 0, "PP": 0, "GF": 0, "GC": 0})

    for p in partidos:
        if p.jugado:
            for f in filas:
                if f["Equipo"] == p.local:
                    local = f
                if f["Equipo"] == p.visitante:
                    visita = f
            local["PJ"] += 1
            visita["PJ"] += 1
            local["GF"] += p.gl
            local["GC"] += p.gv
            visita["GF"] += p.gv
            visita["GC"] += p.gl
            if p.gl > p.gv:
                local["PG"] += 1
                visita["PP"] += 1
            elif p.gl < p.gv:
                visita["PG"] += 1
                local["PP"] += 1
            else:
                local["PE"] += 1
                visita["PE"] += 1

    for f in filas:
        f["DG"] = f["GF"] - f["GC"]
        f["PTS"] = f["PG"] * 3 + f["PE"]
        if f["PJ"] > 0:
            f["PROM"] = f["GF"] / f["PJ"]
            f["EFI"] = f["PTS"] / (3 * f["PJ"]) * 100
        else:
            f["PROM"] = 0.0
            f["EFI"] = 0.0

    filas.sort(key=criterio)
    return filas


def criterio(f):
    # Puntos (desc), DG (desc), GF (desc), nombre (alfabético)
    return (-f["PTS"], -f["DG"], -f["GF"], f["Equipo"])


def actualizar_lista():
    lista.delete(0, tk.END)
    for e in equipos:
        lista.insert(tk.END, e)


def actualizar_partidos():
    tabla.delete(*tabla.get_children())
    for i in range(len(partidos)):
        p = partidos[i]
        if p.jugado:
            marcador = str(p.gl) + " - " + str(p.gv)
            estado = "Jugado"
        else:
            marcador = "Pendiente"
            estado = "Pendiente"
        # iid = posición del partido en la lista "partidos"
        tabla.insert("", "end", iid=str(i), values=(i + 1, p.jornada, p.local, p.visitante, marcador, estado))


def actualizar_posiciones():
    tpos.delete(*tpos.get_children())
    filas = calcular_tabla()
    for i in range(len(filas)):
        f = filas[i]
        tpos.insert("", "end", values=(i + 1, f["Equipo"], f["PJ"], f["PG"], f["PE"], f["PP"],
                                       f["GF"], f["GC"], f["DG"], f["PTS"],
                                       "%.2f" % f["PROM"], "%.1f%%" % f["EFI"]))


def actualizar_estadisticas():
    # goles por partido de los partidos ya jugados
    goles = []
    for p in partidos:
        if p.jugado:
            goles.append(p.gl + p.gv)
    n = len(goles)
    total = sum(goles)
    textos_stats[0].config(text=str(n) + " / " + str(len(partidos) - n))
    textos_stats[1].config(text=str(total))

    if n > 0:
        promedio = total / n
        textos_stats[2].config(text="%.2f" % promedio)
    else:
        promedio = 0
        textos_stats[2].config(text="0.00")

    if n >= 2:
        suma = 0
        for g in goles:
            suma += (g - promedio) ** 2
        s = math.sqrt(suma / (n - 1))
        textos_stats[3].config(text="%.2f" % s)
    else:
        textos_stats[3].config(text="N/A")

    # equipo más goleador y mejor arco (solo equipos con PJ >= 1)
    mejor_goleador = None
    mejor_arco = None
    for f in calcular_tabla():
        if f["PJ"] >= 1:
            if mejor_goleador is None or f["GF"] > mejor_goleador["GF"]:
                mejor_goleador = f
            if mejor_arco is None or f["GC"] / f["PJ"] < mejor_arco["GC"] / mejor_arco["PJ"]:
                mejor_arco = f
    if mejor_goleador is None:
        textos_stats[4].config(text="N/A")
        textos_stats[5].config(text="N/A")
    else:
        textos_stats[4].config(text=mejor_goleador["Equipo"] + " (" + str(mejor_goleador["GF"]) + " goles)")
        prom_gc = mejor_arco["GC"] / mejor_arco["PJ"]
        textos_stats[5].config(text=mejor_arco["Equipo"] + " (%.2f goles en contra por partido)" % prom_gc)


def actualizar_barra():
    jugados = 0
    for p in partidos:
        if p.jugado:
            jugados += 1
    barra.config(text="  Equipos: " + str(len(equipos)) + "   |   Partidos jugados: " + str(jugados)
                      + " de " + str(len(partidos)) + "   |   Último resultado: " + ultimo)


def actualizar_todo():
    actualizar_lista()
    actualizar_partidos()
    actualizar_posiciones()
    actualizar_estadisticas()
    actualizar_barra()


def puede_cambiar_equipos():
    """Si ya hay fixture, avisa que se borrará."""
    global ultimo
    if len(partidos) > 0:
        if messagebox.askyesno("Fixture existente", "Cambiar los equipos borrará el fixture. ¿Continuar?"):
            partidos.clear()
            ultimo = "Ninguno"
            return True
        return False
    return True


def agregar_equipo():
    nombre = ent1.get().strip()
    if nombre == "":
        messagebox.showwarning("Atención", "Escriba el nombre del equipo.")
        return
    for e in equipos:
        if e.lower() == nombre.lower():
            messagebox.showwarning("Atención", "Ese equipo ya existe.")
            return
    if puede_cambiar_equipos():
        equipos.append(nombre)
        ent1.delete(0, tk.END)
        actualizar_todo()


def eliminar_equipo():
    seleccion = lista.curselection()
    if len(seleccion) == 0:
        messagebox.showwarning("Atención", "Seleccione un equipo de la lista.")
        return
    if puede_cambiar_equipos():
        equipos.pop(seleccion[0])
        actualizar_todo()


def cargar_ejemplo():
    global ultimo
    if len(equipos) > 0:
        if not messagebox.askyesno("Cargar ejemplo", "Se reemplazarán los equipos actuales. ¿Continuar?"):
            return
    equipos.clear()
    partidos.clear()
    ultimo = "Ninguno"
    for nombre in ["Tigres", "Leones", "Águilas", "Halcones", "Pumas", "Lobos"]:
        equipos.append(nombre)
    actualizar_todo()


def generar_fixture():
    global ultimo
    if len(equipos) < 2:
        messagebox.showwarning("Atención", "Se necesitan al menos 2 equipos.")
        return
    if len(partidos) > 0:
        if not messagebox.askyesno("Fixture existente",
                                   "Ya existe un fixture. ¿Desea regenerarlo? (se reiniciarán los marcadores)"):
            return
    partidos.clear()
    ultimo = "Ninguno"

    # Método del círculo: el primer equipo queda fijo y los demás rotan.
    rotacion = equipos[:]
    if len(rotacion) % 2 == 1:
        rotacion.append("Descansa")      # equipo ficticio si son impares
    n = len(rotacion)
    for ronda in range(n - 1):
        for i in range(n // 2):
            a = rotacion[i]
            b = rotacion[n - 1 - i]
            if a != "Descansa" and b != "Descansa":
                partidos.append(Partido(ronda + 1, a, b))
        # rotar: el último pasa a la segunda posición
        ultimo_eq = rotacion.pop()
        rotacion.insert(1, ultimo_eq)
    actualizar_todo()


def obtener_partido():
    seleccion = tabla.selection()
    if len(seleccion) == 0:
        messagebox.showwarning("Atención", "Seleccione un partido de la tabla.")
        return None
    return partidos[int(seleccion[0])]


def registrar(p, gl, gv):
    global ultimo
    p.gl = gl
    p.gv = gv
    p.jugado = True
    ultimo = "J" + str(p.jornada) + ": " + p.local + " " + str(gl) + " - " + str(gv) + " " + p.visitante
    ent2.delete(0, tk.END)
    ent3.delete(0, tk.END)
    actualizar_todo()


def guardar_resultado():
    p = obtener_partido()
    if p is None:
        return
    try:
        gl = int(ent2.get())
        gv = int(ent3.get())
    except ValueError:
        messagebox.showerror("Error", "Los goles deben ser números enteros.")
        return
    if gl < 0 or gv < 0:
        messagebox.showerror("Error", "Los goles deben ser mayores o iguales a 0.")
        return
    registrar(p, gl, gv)


def simular_partido():
    p = obtener_partido()
    if p is None:
        return
    # Goles de 0 a 5 con probabilidades ponderadas (más probable 0-2 goles)
    opciones = [0, 1, 2, 3, 4, 5]
    pesos_local = [20, 32, 26, 14, 6, 2]
    pesos_visita = [28, 34, 22, 10, 4, 2]
    gl = random.choices(opciones, weights=pesos_local)[0]
    gv = random.choices(opciones, weights=pesos_visita)[0]
    registrar(p, gl, gv)


def al_seleccionar(event):
    """Al hacer clic en un partido jugado, muestra sus goles en los Entry."""
    seleccion = tabla.selection()
    if len(seleccion) == 0:
        return
    p = partidos[int(seleccion[0])]
    ent2.delete(0, tk.END)
    ent3.delete(0, tk.END)
    if p.jugado:
        ent2.insert(0, str(p.gl))
        ent3.insert(0, str(p.gv))


# ------------------------------------------------------------ CONEXIONES
bt1.config(command=agregar_equipo)
bt2.config(command=eliminar_equipo)
bt6.config(command=cargar_ejemplo)
bt3.config(command=generar_fixture)
bt4.config(command=guardar_resultado)
bt5.config(command=simular_partido)
tabla.bind("<<TreeviewSelect>>", al_seleccionar)

actualizar_todo()
x.mainloop()