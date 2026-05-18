from app.api.schemas.phone import PhoneInput
from app.application.dto.phone import PhoneData


def convert_to_phone_data(input: PhoneInput) -> PhoneData:
    return PhoneData(
        brand=input.brand,
        model=input.model,
        sd_card=input.sd_card,
        main_camera=input.main_camera,
        resolution=input.resolution,
        display=input.display,
        sim_card=input.sim_card,
        os=input.os,
        color=input.color,
        region=input.region,
        location=input.location,
        storage_gb=input.storage_gb,
        ram_gb=input.ram_gb,
        screen_size_inch=input.screen_size_inch,
        selfie_camera_mp=input.selfie_camera_mp,
        battery_mah=input.battery_mah
    )
