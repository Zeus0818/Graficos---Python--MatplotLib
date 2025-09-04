import matplotlib.pyplot as plt

# Datos
categorias = ["A", "B", "C", "D"]
valores = [5, 7, 3, 8]

# Crear el gráfico
plt.bar(categorias, valores, color="orange")

# Personalización
plt.title("Gráfico de Barras")
plt.xlabel("Categorías")
plt.ylabel("Valores")

# Mostrar
plt.show()
