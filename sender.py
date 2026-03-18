#%%

import argparse
import dotenv
import os
import boto3
from tqdm import tqdm


dotenv.load_dotenv()

#%%

AWS_KEY = os.getenv("AWS_KEY")
AWS_SECRET_KEY = os.getenv("AWS_SECRET_KEY")

#%%

class Sender:

    def __init__(self, bucket_name, bucket_folder):
        self.bucket_name = bucket_name
        self.bucket_folder = bucket_folder

        # Conexão com o S3
        self.s3 = boto3.client("s3",
                                aws_access_key_id=AWS_KEY,
                                aws_secret_access_key=AWS_SECRET_KEY,
                                region_name="us-east-2")

    def process_file(self, filename):
        # 1. Pega apenas o nome do arquivo (ex: 1990_02_R.parquet)
        # Usamos o .replace para garantir que funcione mesmo se o caminho vier com \
        file_name_only = filename.replace("\\", "/").split("/")[-1]
        
        # 2. CORREÇÃO PARA WINDOWS 11:
        # Não usamos os.path.join aqui, pois ele colocaria \. 
        # Forçamos a barra / e limpamos qualquer barra invertida residual.
        bucket_path = f"{self.bucket_folder}/{file_name_only}".replace("\\", "/")

        try:
            print(f"Enviando para: s3://{self.bucket_name}/{bucket_path}")
            
            self.s3.upload_file(filename,
                                self.bucket_name,
                                bucket_path)
            
            print("✅ Upload realizado com sucesso!")
            
            # 3. Remove o arquivo local (apenas se o upload deu certo)
            if os.path.exists(filename):
                os.remove(filename)
            return True

        except Exception as err:
            print(f"Erro no upload: {err}")
            return False
        
    def process_folder(self, folder):
        files = os.listdir(folder)
        for f in tqdm(files):
            self.process_file(os.path.join(folder, f).replace("\\", "/"))
        
#%%

if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument("--bucket", type=str)
    parser.add_argument("--bucket_path", type=str)
    parser.add_argument("--folder", default="data", type=str)
    args = parser.parse_args()


    if args.bucket:
        send = Sender(args.bucket, args.bucket_path)
        send.process_folder(args.folder)

    else:
        print("Sem bucket definido")