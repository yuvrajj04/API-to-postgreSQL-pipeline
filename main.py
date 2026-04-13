from pipeline.extract import extract_data
from pipeline.transform import transform_data
from pipeline.load import load_data,load_raw_data,get_last_loaded_id

def run_pipeline():
    raw_data = extract_data()
    load_raw_data(raw_data) #loading raw data

    # Get last processed ID
    last_id = get_last_loaded_id()

    clean_data = transform_data(raw_data,last_id) #cleaning data

    if not clean_data:
        print("No new data to process.")
        return
    
    load_data(clean_data) #loading cleaned data
    
    print("Pipeline executed successfully 🚀")

if __name__ == "__main__":
    run_pipeline()