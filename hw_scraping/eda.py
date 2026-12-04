import os
import warnings
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

warnings.filterwarnings("ignore")
sns.set_theme(style="whitegrid")
os.makedirs("plots", exist_ok=True)

# Загрузка данных
df = pd.read_csv("dataset.csv")

# 3.1. Первичный осмотр
print("=== 3.1. Первичный осмотр ===")
print(f"Размер датасета: {df.shape} (строк, столбцов)")
print(df.head().to_string())
print("\nТипы данных:\n", df.dtypes)
df.info()

# 3.2. Проверка качества данных
print("\n=== 3.2. Проверка качества ===")
print("Пропуски:\n", df.isna().sum())
print("Дубликаты:", df.duplicated().sum())

# Приведение типов
df["score"] = pd.to_numeric(df["score"], errors="coerce").fillna(0).astype(int)
df["comments"] = pd.to_numeric(df["comments"], errors="coerce").fillna(0).astype(int)
df["rank"] = pd.to_numeric(df["rank"], errors="coerce")

# 3.3. Описательная статистика
print("\n=== 3.3. Статистика ===")
print(df[["rank", "score", "comments", "title_length"]].describe().round(2))
print("\nАсимметрия (skew):\n", df[["score", "comments"]].skew().round(2))
print("\nТоп-5 доменов:\n", df["domain"].value_counts().head(5))

# 3.4. Распределения (графики)
plt.figure(figsize=(8, 4))
sns.histplot(df["score"], bins=20, kde=True)
plt.title("Распределение баллов (score) на Hacker News")
plt.savefig("plots/score_hist.png")
plt.close()

plt.figure(figsize=(10, 5))
df["domain"].value_counts().head(10).plot(kind="bar")
plt.title("Топ-10 доменов на Hacker News")
plt.savefig("plots/top_domains.png")
plt.close()

# 3.5. Выбросы по IQR
q1 = df["score"].quantile(0.25)
q3 = df["score"].quantile(0.75)
iqr = q3 - q1
outliers = df[(df["score"] < q1 - 1.5 * iqr) | (df["score"] > q3 + 1.5 * iqr)]
print(f"\n=== 3.5. Выбросы ===")
print(f"Найдено выбросов по баллам (IQR): {len(outliers)}")
if len(outliers) > 0:
    print(outliers[["title", "score"]].head(3).to_string())

# 3.6. Связи между признаками
print("\n=== 3.6. Корреляции ===")
corr = df[["score", "comments", "title_length"]].corr(method="spearman")
print(corr.round(3))

plt.figure(figsize=(6, 4))
sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Матрица корреляций Спирмена")
plt.savefig("plots/corr_heatmap.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="score", y="comments")
plt.title("Связь баллов и комментариев")
plt.savefig("plots/score_vs_comments.png")
plt.close()

# Проверка гипотез
print("\n=== ПРОВЕРКА ГИПОТЕЗ ===")
print("Гипотеза 1: Баллы и комментарии связаны положительно.")
print(f"Коэфф. Спирмена: {corr.loc['score', 'comments']:.3f}")

print("\nГипотеза 2: Длина заголовка влияет на баллы.")
print(f"Коэфф. Спирмена: {corr.loc['score', 'title_length']:.3f}")

print("\nАнализ завершен. Графики сохранены в папке 'plots'.")