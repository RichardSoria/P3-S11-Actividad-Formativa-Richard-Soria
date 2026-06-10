import streamlit as st
import pandas as pd


# ==========================================
# 1. MODELO: Entidad de Datos
# ==========================================
class Ruta:
    def __init__(self, origen, destino, tiempo):
        self.origen = origen
        self.destino = destino
        self.tiempo = tiempo


# ==========================================
# 2. CONTROLADOR: Algoritmo de Kruskal (Union-Find)
# ==========================================
class OptimizadorKruskal:
    def __init__(self, rutas):
        # Ordenamos las rutas de menor a mayor tiempo (Paso 1 de Kruskal)
        self.rutas = sorted(rutas, key=lambda r: r.tiempo)
        self.ciudades = set()
        for r in rutas:
            self.ciudades.add(r.origen)
            self.ciudades.add(r.destino)

        # Estructuras para evitar ciclos (Union-Find)
        self.padre = {ciudad: ciudad for ciudad in self.ciudades}
        self.rango = {ciudad: 0 for ciudad in self.ciudades}

        self.rutas_aceptadas = []
        self.log_proceso = []
        self.tiempo_total = 0.0

    def encontrar(self, ciudad):
        if self.padre[ciudad] == ciudad:
            return ciudad
        self.padre[ciudad] = self.encontrar(self.padre[ciudad])
        return self.padre[ciudad]

    def unir(self, ciudad1, ciudad2):
        raiz1 = self.encontrar(ciudad1)
        raiz2 = self.encontrar(ciudad2)

        if raiz1 != raiz2:
            if self.rango[raiz1] > self.rango[raiz2]:
                self.padre[raiz2] = raiz1
            elif self.rango[raiz1] < self.rango[raiz2]:
                self.padre[raiz1] = raiz2
            else:
                self.padre[raiz2] = raiz1
                self.rango[raiz1] += 1
            return True
        return False

    def ejecutar(self):
        # Condición de parada matemática: n-1 aristas
        aristas_necesarias = len(self.ciudades) - 1

        for ruta in self.rutas:
            # Si ya tenemos n-1 aristas, ignoramos el resto
            if len(self.rutas_aceptadas) == aristas_necesarias:
                self.log_proceso.append(
                    f"⚪ Omitida: {ruta.origen} - {ruta.destino} (Condición n-1 cumplida)"
                )
                continue

            # Evaluar si forma ciclo
            if self.unir(ruta.origen, ruta.destino):
                self.rutas_aceptadas.append(ruta)
                self.tiempo_total += ruta.tiempo
                self.log_proceso.append(
                    f"✅ Aceptada: {ruta.origen} - {ruta.destino} ({ruta.tiempo:.3f} h)"
                )
            else:
                self.log_proceso.append(
                    f"❌ Rechazada: {ruta.origen} - {ruta.destino} (Forma ciclo cerrado)"
                )


# ==========================================
# 3. VISTA: Interfaz de Usuario (Streamlit)
# ==========================================
st.set_page_config(page_title="Optimizador de Redes - Kruskal", layout="wide")


def renderizar_ui():
    st.title("🌐 Sistema de Optimización de Fibra Óptica (Algoritmo de Kruskal)")
    st.markdown(
        "Aplicación web desarrollada para automatizar el cálculo del **Árbol de Expansión Mínimo** de la red de ciudades del Ecuador. Basado en la arquitectura Modelo-Vista-Controlador."
    )

    datos_rutas = [
        Ruta("Azogues", "Cuenca", 7.075),
        Ruta("Portoviejo", "Manta", 7.875),
        Ruta("Latacunga", "Ambato", 8.437),
        Ruta("Ambato", "Riobamba", 10.900),
        Ruta("Guaranda", "Riobamba", 14.150),
        Ruta("Quito", "Latacunga", 16.637),
        Ruta("Ibarra", "Quito", 17.287),
        Ruta("Ambato", "Guaranda", 20.816),
        Ruta("Tulcán", "Ibarra", 25.216),
        Ruta("Guayaquil", "Machala", 25.850),
        Ruta("Manta", "Guayaquil", 27.925),
        Ruta("S. Domingo", "Guayaquil", 38.412),
        Ruta("Manta", "Salinas", 43.687),
        Ruta("Riobamba", "Azogues", 44.516),
        Ruta("Manta", "S. Domingo", 44.883),
        Ruta("Quito", "Esmeraldas", 46.666),
        Ruta("Guayaquil", "Salinas", 51.466),
        Ruta("Quito", "S. Domingo", 59.300),
        Ruta("Esmeraldas", "Manta", 65.283),
        Ruta("Guaranda", "Guayaquil", 65.933),
        Ruta("Cuenca", "Guayaquil", 73.666),
        Ruta("Cuenca", "Machala", 85.300),
        Ruta("Riobamba", "Guayaquil", 103.333),
        Ruta("Ibarra", "Esmeraldas", 107.000),
    ]

    optimizador = OptimizadorKruskal(datos_rutas)
    optimizador.ejecutar()

    # Volvemos a poner las 3 pestañas
    tab1, tab2, tab3 = st.tabs(
        ["📋 Datos Originales", "⚙️ Log de Procesamiento", "🗺️ Grafo Resultante"]
    )

    with tab1:
        st.subheader("Matriz de Tiempos Calculados")
        df = pd.DataFrame(
            [
                {
                    "Origen": r.origen,
                    "Destino": r.destino,
                    "Tiempo (h)": f"{r.tiempo:.3f}",
                }
                for r in datos_rutas
            ]
        )
        st.dataframe(df, use_container_width=True)

    with tab2:
        st.subheader("Ejecución Voraz (Paso a Paso)")
        for log in optimizador.log_proceso:
            st.text(log)
        st.divider()
        st.success(
            f"⏱️ **Tiempo Mínimo Total Calculado:** {optimizador.tiempo_total:.2f} horas"
        )

    with tab3:
        st.subheader("Topología de la Red Óptima")

        # Generamos el código DOT dinámicamente con Python
        dot_code = """
        graph RedFibra {
            layout=neato;
            overlap=false;
            splines=true;
            pad=0.5;
            node [shape=circle, style=filled, fillcolor="#4CAF50", fontcolor=white, fontname="Helvetica-Bold", width=0.75, fixedsize=true];
            edge [color="#555555", fontname="Helvetica", fontsize=9, fontcolor=red, penwidth=1.5, len=1.5];
        """

        # Añadimos automáticamente las rutas aprobadas por el controlador
        for r in optimizador.rutas_aceptadas:
            dot_code += (
                f'    "{r.origen}" -- "{r.destino}" [label=" {r.tiempo:.2f} h "];\n'
            )

        dot_code += "}"

        # Streamlit renderiza el DOT nativamente
        st.graphviz_chart(dot_code, use_container_width=True)


if __name__ == "__main__":
    renderizar_ui()
