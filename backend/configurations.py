import os
import dotenv

dotenv.load_dotenv()

# Load environment variables from a .env file

mongo_uri = os.getenv("mongo_uri")