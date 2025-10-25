import pandas as pd

data = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Score": [85, 90, 95]
})

print("Data:")
print(data)
print("\nAverage Score:", data["Score"].mean())
