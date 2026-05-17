from fastapi import FastAPI

import pickle
import pandas as pd
import logging
from typing import List, Optional
import uvicorn
from sklearn.preprocessing import StandardScaler, OrdinalEncoder

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Загрузка модели (замените путь на свой)
try:
    with open("cars.joblib", "rb") as f:
        model = pickle.load(f)
    logger.info("Model loaded successfully")

except Exception as e:
    logger.error(f"Error loading model: {e}")
    # raise

with open("power.joblib", "rb") as file:
    predict2price = pickle.load(file)


app = FastAPI(title="Car Price")


def clear_data(df):
    cat_columns = ["Make", "Model", "Style", "Fuel_type", "Transmission"]
    num_columns = ["Year", "Distance", "Engine_capacity(cm3)", "Price(euro)"]
    ordinal = OrdinalEncoder()
    ordinal.fit(df[cat_columns])
    Ordinal_encoded = ordinal.transform(df[cat_columns])
    df_ordinal = pd.DataFrame(Ordinal_encoded, columns=cat_columns)
    df[cat_columns] = df_ordinal[cat_columns]
    return df


def featurize(dframe):
    """
    Генерация новых признаков
    """
    dframe["Distance_by_year"] = dframe["Distance"] / (2022 - dframe["Year"])
    dframe["age"] = 2024 - dframe["Year"]
    mean_engine_cap = dframe.groupby("Style")["Engine_capacity"].mean()
    dframe["eng_cap_diff"] = dframe.apply(
        lambda row: abs(row["Engine_capacity"] - mean_engine_cap[row["Style"]]), axis=1
    )

    max_engine_cap = dframe.groupby("Style")["Engine_capacity"].max()
    dframe["eng_cap_diff_max"] = dframe.apply(
        lambda row: abs(row["Engine_capacity"] - max_engine_cap[row["Style"]]), axis=1
    )
    return dframe

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8005)
