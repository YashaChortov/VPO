import matplotlib.pyplot as plt
import pandas as pd

# Читаем историю стресс-теста
history = pd.read_csv("reports/lab5/stress_stats_history.csv")

# Очищаем данные от пустых значений
history = history.dropna(subset=["User Count", "Total Average Response Time", "95%"])

plt.figure(figsize=(12, 6))

# Строим графики среднего времени и 95-го процентиля
plt.plot(history["User Count"], history["Total Average Response Time"], marker="o", label="Среднее время отклика", color="blue")
plt.plot(history["User Count"], history["95%"].astype(float), marker="s", label="95-й процентиль", color="orange")

plt.xlabel("Количество пользователей (User Count)")
plt.ylabel("Время отклика, мс")
plt.title("Зависимость времени отклика от количества пользователей (Стресс-тест)")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)

# Сохраняем график в ту же папку
plt.savefig("reports/lab5/response_time_vs_users.png", dpi=300, bbox_inches='tight')
print("График успешно сохранен в reports/lab5/response_time_vs_users.png")
plt.show()
