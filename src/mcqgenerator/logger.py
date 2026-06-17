import logging
import os
from datetime import datetime

Log_File=f"{datetime.now().strftime('%Y-%m-%d')}.log"
log_path=os.path.join(os.getcwd(), "logs")
os.makedirs(log_path, exist_ok=True)

Log_file_path=os.path.join(log_path, Log_File)
logging.basicConfig(level=logging.INFO,filename=Log_file_path, format='[%(asctime)s] %(lineno)d %(name)s- %(levelname)s- %(message)s')