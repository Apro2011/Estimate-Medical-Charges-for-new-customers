import pandas as pd
import numpy as np
from urllib.request import urlretrieve

medical_charges_url = "https://raw.githubusercontent.com/JovianML/opendatasets/master/data/medical-charges.csv"
urlretrieve(medical_charges_url, "medical.csv")

medical_df = pd.read_csv("medical.csv")
medical_df.info()
medical_df.describe().to_csv("temp.csv")

