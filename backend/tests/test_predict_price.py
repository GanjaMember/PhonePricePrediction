from unittest.mock import patch


@patch("app.infra.repositories.data_store_repo.DataStore.save_prediction")
def test_predict_model_output(mock_save, client):
    payload = {
        "brand": "Samsung",
        "model": "Galaxy S23",
        "sd_card": "no",
        "main_camera": "50MP + 12MP + 10MP",
        "resolution": "2340 x 1080",
        "display": "AMOLED",
        "sim_card": "Dual SIM",
        "os": "Android",
        "color": "Black",
        "region": "Europe",
        "location": "Amsterdam",
        "storage_gb": 256,
        "ram_gb": 8,
        "screen_size_inch": 6.1,
        "selfie_camera_mp": 12,
        "battery_mah": 3900
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    data = response.json()

    assert "predicted_price" in data
    assert isinstance(data["predicted_price"], float)

    assert data["predicted_price"] > 0
