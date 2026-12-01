import pandas as pd

def load_data(path):
    """reads a csv file """
    return pd.read_csv(path, sep = "\t")