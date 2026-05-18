from sqlalchemy.ext.asyncio import AsyncEngine, async_engine_from_config
from app.infra.config.database import get_db_settings


def get_engine() -> AsyncEngine:
    cfg = get_db_settings()
    return async_engine_from_config(
        {
            "url": str(cfg.url),
            "pool_size": cfg.pool_size,
            "echo": cfg.echo,
        },
        prefix="",
    )
