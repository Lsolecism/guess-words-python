import sys
import logging

from init import create_app

logging.basicConfig(stream=sys.stderr)
sys.path.insert(0, "/data/www/homework")

application = create_app()
print("Starting application")