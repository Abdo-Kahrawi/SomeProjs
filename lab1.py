import numpy as np
import matplotlib.pyplot as plt
import ISLP as stats
import pandas as pd
import kagglehub
import os


x = np.array([[1,2], [3,4]])
y = np.array([[5,2], [9,4]])

print(x + y)

rng = np.random.default_rng(45)
print(rng.normal(size = 40, loc = 12, scale = 2))
k = rng.standard_normal((3,3))
print(k)

rng3 = np.random.default_rng(seed=42)
x = np.linspace(0, 10, 20)
y = x ** 2

fig , ax = plt.subplots(figsize =(8, 8))
x = rng.standard_normal(100)
y = rng.standard_normal(100)
ax.plot(x, y, 'o')
ax.set_xlabel('This is x axis, dude!')
ax.set_ylabel('This is y axis, dude!')
ax.set_title('This is title, dude!')
fig.set_size_inches(2,2)

fig , axes = plt.subplots(nrows =2, ncols =3, figsize =(10 , 5))
x = rng.standard_normal(100)
y = rng.standard_normal(100)
axes[0,0].plot(x, y, 'o')
axes[0,1].plot(x, y, '+')
axes[0,0].set_xlabel('This is x axis, dude!')
axes[0,0].set_ylabel('This is y axis, dude!')
axes[0,0].set_title('This is title, dude!')
fig , ax = plt.subplots(figsize =(8, 8))
x = np.linspace (-np.pi , np.pi , 50)
y = x
f = np.multiply .outer(np.cos(y), 1 / (1 + x**2))
ax.contour(x, y, f, levels= 10)
bibo = np.linspace(0, 10, 11)
print(bibo)
bibo2 = np.arange(0, 100)
matrix = np.array(bibo2).reshape((10,10))
idx = matrix[[0,2,3]][:, [1,2,4]]
inter = np.ix_([1,2],[3,4])
idx2 = matrix[np.ix_([0,2,3], [1,2,4])]
keep = np.zeros(matrix.shape[0], bool)
keep[[1,3]] = True
kiko = matrix[keep]


print(idx is idx2)
print(bibo2)
print(idx)
print(idx2)
print(idx == idx2)
print(np.array_equal(idx, idx2))
print(kiko)

auto = pd.read_csv("auto.csv")
auto_new = auto.dropna()
auto["horsepower"] = pd.to_numeric(auto["horsepower"], errors='coerce')
print(auto["horsepower"].sum())
print(auto)
print(auto["horsepower"])
print(auto["horsepower"].sum())
auto = auto_new
print(auto.columns)
idx_80 = auto['year'] > 80
print(auto[idx_80])
part = "toyota"
mask = auto["name"].str.contains(part, case = False)

toyota_cars = auto[mask]
print(toyota_cars)
part2 = "vw"
mask2 = auto["name"].str.contains(part2, case = False)
vw_cars = auto[mask2]
print(vw_cars)
name_n_year = auto[["name", "year"]]
print(name_n_year.head(100))
print(auto["name"].is_unique)
auto_re = auto.set_index("name")
rows = ["ford galaxie 500", "chevrolet chevelle malibu"]
cols = ["displacement", "year", "origin"]
print(auto_re.iloc[[3,4],[2,3,4]])
biko = auto_re.loc[rows, cols]
print(biko)
nice_var = auto_re.loc[lambda df: df["origin"] > 2, cols]
print(nice_var)

