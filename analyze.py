import pandas as pd

data = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Score": [85, 90, 95]
})

data["Passed"] = data["Score"] >= 90
print("Data:")
print(data)
print("\nWith Pass Flag:")
print("\nAverage Score:", data["Score"].mean())
print(data)
