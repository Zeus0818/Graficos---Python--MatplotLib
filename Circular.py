import matplotlib.pyplot as plt

# Datos
etiquetas = ["Python", "Java", "C++", "JavaScript"]
porcentajes = [40, 25, 20, 15]

# Crear gráfico circular
plt.pie(porcentajes, labels=etiquetas, autopct="%1.1f%%", startangle=90)

# Título
plt.title("Lenguajes más usados")

# Mostrar
plt.show()
