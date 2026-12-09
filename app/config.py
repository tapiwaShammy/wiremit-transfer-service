
import os

# Load the database connection URL from environment variables.
# The fallback is for running the application locally.
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://postgres:wiremit_dev_password@localhost:5432/wiremit_db"
)

# Application settings
APP_NAME = "Wiremit Transfer Service"
APP_VERSION = "1.0.0"
