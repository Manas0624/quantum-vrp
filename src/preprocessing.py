import pandas as pd
from scipy.spatial.distance import cdist

class DataPreprocessor:

    def __init__(self, customer_file, vehicle_file):
        self.customers = pd.read_csv(customer_file)
        self.vehicles = pd.read_csv(vehicle_file)

    def show_data(self):
        print("Customers Data:")
        print(self.customers)

        print("\nVehicle Data:")
        print(self.vehicles)

    def compute_distance_matrix(self):
        coords = self.customers[['latitude', 'longitude']].values
        matrix = cdist(coords, coords, metric='euclidean')
        return matrix
    