# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
import json

records = []

with open("/Users/xiaodanli/Downloads/daily_14.json") as f:
    for line in f:
        obj = json.loads(line)
        records.append(obj)

rows = []
for city_record in records:
    city = city_record["city"]["name"]
    country = city_record["city"]["country"]
    
    for day in city_record["data"]:
        row = {
            "city" : city,
            "country" : country,
            "date" : day["dt"],
            "temp_day": day["temp"]["day"],
            "temp_min": day["temp"]["min"],
            "temp_max": day["temp"]["max"],
            "humidity": day["humidity"],
            "weather_description": day["weather"][0]["description"]
            }
        rows.append(row)

import pandas as pd
df = pd.DataFrame(rows)
print(df.head())
