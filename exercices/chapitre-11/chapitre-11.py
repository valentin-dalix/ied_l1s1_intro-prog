# #numpy
import numpy as np
# print(np.__version__)

# a = np.array([1, 2, 3, 4, 5])
# print(a)
# print(a.shape)
# print(a.dtype)

# m = np.array([[1, 2, 3],
#               [4, 5, 6]])
# print(m)
# print(m.shape)
# print(m[1, 2])

# x = np.array([1, 2, 3, 4])
# y = np.array([10, 20, 30, 40])
# print (x + y)
# print(x * 2)
# print(x ** 2)


# #pandas
import pandas as pd

# data = {
#     "Name": ["Valentin", "Anastasia", "Isabella"],
#     "Age": [34, 20, 24],
#     "City": ["Villemandeur", "Novosibirsk", "Big Lake AK"],
# }
# df = pd.DataFrame(data)
# print(df)

# print(df.shape)
# print(df.columns)
# print(df.describe())
# print(df.info())

# print(df["Age"])
# print(df[df["Age"] > 24])
# print(df.loc[0])
# print(df.iloc[1, 0])

# print(df)

# df.to_csv("tableau-recapitulatif.csv", index=False)

# #matplotlib
import matplotlib.pyplot as plt

# x = [1, 2, 3, 4, 5]
# y1 = [1, 4, 9, 16, 25]
# y2 = [2, 3, 5, 7, 11]

# plt.plot(x, y1, label="Carres", color="blue", marker="o")
# plt.plot(x, y2, label="Premiers", color="red", linestyle="--")
# plt.title("Comparaison")
# plt.xlabel("x")
# plt.ylabel("y")
# plt.legend()
# plt.grid(True)
# plt.savefig("graphique.png")
# plt.show()

# notes = np.random.normal(12, 3, 200)
# plt.hist(notes, bins=15, color="skyblue", edgecolor="black")
# plt.title("Distribution des notes")
# plt.xlabel("Note")
# plt.ylabel("Fréquence")
# plt.show()

# t = np.linspace(0, 2 * np.pi, 100)
# plt.plot(t, np.sin(t), label="sin")
# plt.plot(t, np.cos(t), label="cos")
# plt.legend()
# plt.title("Fonctions trigonométriques")
# plt.show()

#1
randomizer = np.random.rand(100)
print(randomizer.mean())

#2
donnees = {
    "Nom": ["Valentin", "Anastasia", "Isabella", "Bob", "Marit"],
    "Age": [34, 20, 24, 24, 18],
    "Notes": [20, 18, 14, 14, 17]
}
bulletins = pd.DataFrame(donnees)
print(bulletins[bulletins["Notes"] > 14])

#3
x = []
y = []
for i in range (0, 11):
    x.append(i)
    y.append(i ** 2)

plt.plot(x, y)
plt.title("Évolution des carrés")
plt.xlabel("x")
plt.ylabel("x^2")
plt.show()