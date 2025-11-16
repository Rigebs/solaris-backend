# app/core/config.py
from pydantic_settings import BaseSettings
from pydantic import Field
from typing import Optional

class Settings(BaseSettings):
    # Database Settings (Loaded from .env)
    DB_USER: str = Field(..., env='DB_USER')
    DB_PASSWORD: str = Field(..., env='DB_PASSWORD')
    DB_HOST: str = Field(..., env='DB_HOST')
    DB_PORT: str = Field(..., env='DB_PORT')
    DB_NAME: str = Field(..., env='DB_NAME')

    # This will hold the fully constructed URL
    DATABASE_URL: Optional[str] = None 

    def model_post_init(self, __context: any) -> None:
        """
        Build the DATABASE_URL string after all fields have been loaded from the .env file.
        """
        # Ensure 'mysql+mysqlconnector' is the correct dialect for your setup
        # Use f-strings to safely inject the loaded environment variables
        self.DATABASE_URL = (
            f"mysql+mysqlconnector://{self.DB_USER}:{self.DB_PASSWORD}@"
            f"{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

    class Config:
        env_file = ".env"
        # The customize_sources method is no longer needed with model_post_init

settings = Settings()