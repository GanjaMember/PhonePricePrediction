from pathlib import Path

ROOT_DIR = Path(__file__).parent.parent.parent.parent.resolve()
DATA_SCALER_PATH = ROOT_DIR / "app/infra/model_files/data_scaler.joblib"
PRICE_SCALER_PATH = ROOT_DIR / "app/infra/model_files/price_scaler.joblib"
FREQUENCY_MAPS_PATH = ROOT_DIR / "app/infra/model_files/frequency_map.joblib"
MODEL_PATH = ROOT_DIR / "app/infra/model_files/model_weights.joblib"
