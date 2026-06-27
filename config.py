from creds import DB_USER, DB_PASSWORD

DB_SERVER = "localhost"
DB_PORT = "5432"
DB_NAME = "flow_crm"
DB_DRIVER = "postgresql+psycopg"
DB_CONNECTION_STRING = f"{DB_DRIVER}://{DB_USER}:{DB_PASSWORD}@{DB_SERVER}:{DB_PORT}/{DB_NAME}"
DB_URL = f"//{DB_SERVER}:{DB_PORT}/{DB_NAME}"