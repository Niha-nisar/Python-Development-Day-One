import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("students_result.csv")

print("Dataset:")
print(df)

df["Total"] = (
    df["marks_english"] +
    df["marks_urdu"] +
    df["marks_maths"] +
    df["marks_science"] +
    df["marks_sst"]
)

df["Average"] = df["Total"] / 5


print("\nStudent Performance:")
print(df[["Name", "Total", "Average"]])


print("\nClass Average Subject-wise:")
print("English:", df["marks_english"].mean())
print("Urdu:", df["marks_urdu"].mean())
print("Maths:", df["marks_maths"].mean())
print("Science:", df["marks_science"].mean())
print("SST:", df["marks_sst"].mean())

topper = df.loc[df["Total"].idxmax()]
print("\nTopper:")
print(topper["Name"], "-", topper["Total"])


plt.figure("Student Marks Analysis", figsize=(8,5))
plt.bar(df["Name"], df["Total"])
plt.title("Total Marks of Students")
plt.xlabel("Students")
plt.ylabel("Total Marks")
plt.xticks(rotation=30)
plt.show()


plt.figure("Student Marks Analysis", figsize=(8,5))
#plt.scatter(df["marks_maths"], df["marks_science"])
plt.scatter(df["Name"], df["Total"])
plt.title("Total Marks")
plt.xlabel("Total Marks")
plt.ylabel("Name")
plt.show()

heatmap_data = df.set_index("Name")
heatmap_data = heatmap_data.drop("RollNo", axis=1)

plt.figure("Students Marks Analysis", figsize=(10, 6))
sns.heatmap(
    heatmap_data,
    annot=True,
    cmap="YlGnBu",
    linewidths=0.5
)

plt.title("Student Marks Heatmap")
plt.xlabel("Subjects")
plt.ylabel("Students")
plt.show()