import os 
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
api_key = "e37cd5ccf7cac83c0b89ca7cb3c1676e"

base_url = "https://api.openweathermap.org/data/2.5/"

def extract_data(city):
    url = f"{base_url}weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    return response.json()

def transform_data(data):
    transformed_data = {
        'city' : data["name"],
        'temperature' : data['main']['temp'],
        'description' : data['weather'][0]['description']
    }
    return transformed_data

def load_data(data,filename):
    df = pd.DataFrame([data])
    df.to_csv(filename, index=False)

def run_etl_pipeline(city):
    data = extract_data(city)
    transformed_data = transform_data(data)
    load_data(transformed_data, 'weather_data.csv')

city = 'London'
run_etl_pipeline(city)
