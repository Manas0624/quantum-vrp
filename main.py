from src.preprocessing import DataPreprocessor

dp = DataPreprocessor(
    "data/customers_small.csv",
    "data/vehicles.csv"
)

dp.show_data()

matrix = dp.compute_distance_matrix()

print("\nDistance Matrix:")
print(matrix)