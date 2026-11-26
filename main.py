cat .envimport os
from dotenv import load_dotenv

load_dotenv()

secret = os.getenv("MY_SECRET")

if secret:
    print("Hello " + secret)
else:
    print("MY_SECRET not found")
