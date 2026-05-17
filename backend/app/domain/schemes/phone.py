from pydantic import BaseModel


# Модель входных данных
class PhoneFeatures(BaseModel):
    brand: str
    model: str
    sd_card: bool
    main_camera: str
    resolution: str
    display: str
    sim_card: str
    os: str
    color: str
    region: str
    location: str
    storage_gb: int
    ram_gb: int
    screen_size_inch: float
    selfie_camera_mp: int
    battery_mah: int
