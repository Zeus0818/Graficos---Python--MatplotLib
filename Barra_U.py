import matplotlib.pyplot as plt

# Datos  de barras de equipos peruanos
equipos = ["Universitario", "Alianza Lima", "Sporting Cristal", "Otros"]
volumen = [45, 30, 15, 10]  # Porcentajes

# Colores personalizados
colores = ["#E6CBA8", "#1E3A8A", "#00BFFF", "#9CA3AF"]
# crema, azul, celeste, gris

# Crear gráfico circular
plt.pie(volumen, labels=equipos, colors=colores, autopct="%1.1f%%", startangle=90)
plt.title("Volumen de barristas de equipos peruanos")
plt.show()

