from dataclasses import dataclass


@dataclass
class PhoneData:
    brand: str
    model: str
    sd_card: str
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
