from app.application.interfaces.data_processor import IDataProcessor
from app.application.dto.phone import PhoneData
from app.application.types import FeatureVector
from app.infra.logger import get_logger
from app.infra.config.app import (
    DATA_SCALER_PATH,
    PRICE_SCALER_PATH,
    FREQUENCY_MAPS_PATH,
)
from typing import Union
import pandas as pd
import numpy as np
from sklearn.preprocessing import (
    StandardScaler,
    PowerTransformer,
)
import re
import pickle
from dataclasses import asdict

Scaler = Union[StandardScaler, PowerTransformer]

logger = get_logger(__name__)


class DataProcessor(IDataProcessor):
    def __init__(self) -> None:
        self.data_scaler: Scaler = None
        self.price_scaler: Scaler = None
        self.frequency_maps: dict = None
        self._load_dependencies()

    # ========== Public API ==========
    def process_data(self, data: PhoneData) -> FeatureVector:
        cleared_data = self._normalize_data(data)
        featurized_data = self._featurize_data(cleared_data)
        scaled_data = self._scale_data(featurized_data.to_numpy(dtype=np.float64))
        return scaled_data

    def inverse_scale_price(self, y_pred: float) -> float:
        if self.price_scaler is None:
            raise Exception("The price scaler isn't loaded")
        unscaled = self.price_scaler.inverse_transform([[y_pred]])
        return unscaled.item()

    # ========== Private API ==========
    def _load_dependencies(self) -> None:
        if self.data_scaler is None:
            with open(DATA_SCALER_PATH, "rb") as file:
                self.data_scaler = pickle.load(file)
            logger.info("Loaded the data scaler successfully")
        if self.price_scaler is None:
            with open(PRICE_SCALER_PATH, "rb") as file:
                self.price_scaler = pickle.load(file)
            logger.info("Loaded the price scaler successfully")
        if self.frequency_maps is None:
            with open(FREQUENCY_MAPS_PATH, "rb") as file:
                self.frequency_maps = pickle.load(file)

    def _normalize_data(self, data: PhoneData) -> pd.DataFrame:
        df = pd.DataFrame([asdict(data)])

        # sd_card (yes/no) -> binary
        df["sd_card"] = df["sd_card"].map({"yes": 1, "no": 0})

        # categorical columns: frequency encoding (count)
        cat_cols = [
            "brand",
            "model",
            "display",
            "os",
            "color",
            "region",
            "location",
            "sim_card",
        ]

        for c in cat_cols:
            df[c] = df[c].fillna("missing").astype(str)
            freq_map = self.frequency_maps[c]
            df[c + "_freq"] = df[c].map(freq_map).fillna(0).astype(float)

        df = df.drop(columns=cat_cols)

        return df

    def _featurize_data(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Generate new features
        """
        df = pd.DataFrame(data)
        logger.info("Create features")
        # ---- Parse main_camera ----
        cams = df["main_camera"].apply(DataProcessor._parse_main_camera)
        df[["cam_count", "cam_max_mp", "cam_mean_mp", "cam_min_mp"]] = pd.DataFrame(
            cams.tolist(), index=df.index
        )
        # ---- Parse resolution ----
        res = df["resolution"].apply(DataProcessor._parse_resolution)
        df[["res_max_w", "res_max_h", "res_sum_mp"]] = pd.DataFrame(
            res.tolist(), index=df.index
        )
        df = df.drop(columns=["main_camera", "resolution"])
        return df

    @staticmethod
    def _parse_resolution(res_str: str) -> tuple:
        """Returns width, height, megapixels (float)"""
        if pd.isna(res_str):
            return np.nan, np.nan, np.nan

        max_w, max_h = 0, 0
        sum_mp = 0
        for res in res_str.split(" / "):
            w, h = map(int, re.split(r"\s*x\s*", res))
            sum_mp += (w * h) / 1e6
            max_w, max_h = max(max_w, w), max(max_h, h)

        return max_w, max_h, sum_mp

    @staticmethod
    def _parse_main_camera(cam_str: str) -> tuple:
        """
        Extracts list of MP-values. Returns:
        cam_count, cam_max_mp, cam_mean_mp, cam_min_mp
        """
        if pd.isna(cam_str):
            return 0, np.nan, np.nan, np.nan
        s = str(cam_str)
        # Searching for "12 MP" and etc. templates
        mps = [int(x) for x in re.findall(r"(\d+)\s*MP", s, flags=re.IGNORECASE)]
        if not mps:
            # Extracting values after commas and colons
            nums = re.findall(r"(\d+)", s)
            # Filtering noisy values and leaving reasonable MP (<500)
            mps = [int(n) for n in nums if 0 < int(n) < 500]
        if not mps:
            return 0, np.nan, np.nan, np.nan
        return len(mps), max(mps), float(sum(mps)) / len(mps), min(mps)

    def _scale_data(self, data: FeatureVector) -> FeatureVector:
        if self.data_scaler is None:
            raise Exception("The data scaler isn't loaded")
        return self.data_scaler.transform(data)


_processor = DataProcessor()


def get_processor() -> DataProcessor:
    return _processor
