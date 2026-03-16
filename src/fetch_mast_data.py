import numpy as np
import pandas as pd
from astroquery.mast import Observations

TARGET = "WASP-39b"
OUTPUT_CSV = "wasp39b_mast_results.csv"

def query_target(target_name):
    print(f"Querying MAST for: {target_name}")
    
    obs_table = Observations.query_criteria(
        target_name=target_name,
        obs_collection=["JWST", "HST"],
        dataproduct_type="spectrum"
    )
    
    print(f"Found {len(obs_table)} observations")
    return obs_table

def save_results(obs_table, outfile):
    df = obs_table.to_pandas()
    df.to_csv(outfile, index=False)
    print(f"Saved to {outfile}")

def get_data_products(obs_table):
    print("Fetching data product list...")
    products = Observations.get_product_list(obs_table)
    print(f"Total products found: {len(products)}")
    return products

def filter_to_spectra(products):
    # Filter for 1D extracted spectra
    filtered = Observations.filter_products(
        products,
        productSubGroupDescription="X1D",
        extension="fits"
    )
    
    print(f"Filtered down to: {len(filtered)} products")
    return filtered

if __name__ == "__main__":
    obs = query_target(TARGET)
    
    if len(obs) > 0:
        save_results(obs, OUTPUT_CSV)
        
        # products = get_data_products(obs[:5])
        # spectra = filter_to_spectra(products)
        # TODO: Add download method 
    else:
        print("No results found.")