
"""
Dashboard completo de análisis de datos empresariales simulados.
Incluye múltiples visualizaciones para explorar métricas clave.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def cargar_datos() -> pd.DataFrame:
    """
    Crea un DataFrame con datos simulados de una empresa.

    Retorna:
        pd.DataFrame: Datos mensuales de ventas, usuarios, gastos y visitas.
    """
    data = {
        "Mes": ["Enero", "Febrero", "Marzo", "Abril", "Mayo"],
        "Ventas": [120, 150, 170, 160, 200],
        "Usuarios": [80, 90, 100, 95, 120],
        "Gastos": [60, 70, 65, 75, 80],
        "Visitas": [300, 340, 360, 355, 420],
    }
    return pd.DataFrame(data)


def crear_dashboard(df: pd.DataFrame) -> None:
    """
    Construye un dashboard con 8 gráficos para análisis exploratorio.
    """

    sns.set_style("whitegrid")

    fig, axs = plt.subplots(4, 2, figsize=(16, 18))
    fig.suptitle(
        "Dashboard de Análisis de Datos Empresariales",
        fontsize=18,
        fontweight="bold",
    )

    # 1. Barras - Ventas por mes
    axs[0, 0].bar(df["Mes"], df["Ventas"])
    axs[0, 0].set_title("Ventas por Mes")
    axs[0, 0].set_ylabel("Ventas")

    # 2. Línea - Usuarios
    axs[0, 1].plot(df["Mes"], df["Usuarios"], marker="o", linewidth=2)
    axs[0, 1].set_title("Usuarios Nuevos por Mes")
    axs[0, 1].set_ylabel("Usuarios")

    # 3. Circular - Gastos
    axs[1, 0].pie(
        df["Gastos"],
        labels=df["Mes"],
        autopct="%1.1f%%",
        startangle=90,
    )
    axs[1, 0].set_title("Distribución de Gastos")

    # 4. Histograma - Ventas
    axs[1, 1].hist(df["Ventas"], bins=5)
    axs[1, 1].set_title("Distribución de Ventas")
    axs[1, 1].set_xlabel("Ventas")

    # 5. Dispersión - Usuarios vs Ventas
    axs[2, 0].scatter(df["Usuarios"], df["Ventas"])
    axs[2, 0].set_title("Usuarios vs Ventas")
    axs[2, 0].set_xlabel("Usuarios")
    axs[2, 0].set_ylabel("Ventas")

    # 6. Área - Visitas
    axs[2, 1].fill_between(df["Mes"], df["Visitas"], alpha=0.4)
    axs[2, 1].plot(df["Mes"], df["Visitas"], marker="o")
    axs[2, 1].set_title("Evolución de Visitas Web")
    axs[2, 1].set_ylabel("Visitas")

    # 7. Boxplot - Comparación
    axs[3, 0].boxplot(
        [df["Ventas"], df["Usuarios"], df["Gastos"]],
        tick_labels=["Ventas", "Usuarios", "Gastos"],
    )
    axs[3, 0].set_title("Comparación de Métricas")

    # 8. Heatmap - Correlación
    matriz_corr = df[["Ventas", "Usuarios", "Gastos", "Visitas"]].corr()
    sns.heatmap(matriz_corr, annot=True, cmap="coolwarm", ax=axs[3, 1])
    axs[3, 1].set_title("Correlación entre Variables")

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.show()


def main() -> None:
    """
    Función principal del programa.
    """
    df = cargar_datos()
    crear_dashboard(df)


if __name__ == "__main__":
    main()
