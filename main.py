#%%



import datetime

import time

import os

import dotenv

import datetime

from collect import CollectResults

from sender import Sender



dotenv.load_dotenv()



BUCKET_NAME = os.getenv("BUCKET_NAME")



while True:

    print("Iniciando o processo...")





    print("Iniciando coleta de dados...")

    collect_data = CollectResults(years=[datetime.datetime.now().year])

    collect_data.process_years()



    print("Enviando dados para o S3...")

    sender_data = Sender(bucket_name=BUCKET_NAME, bucket_folder="f1/results")

    sender_data.process_folder("data/")



    print("Interação concluída.")

    time.sleep(60*60*6)