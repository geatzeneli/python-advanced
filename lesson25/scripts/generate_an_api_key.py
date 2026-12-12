from uuid import uuid4
from dotenv import load_dotenv,set_key
import os

def save_api_key():
    load_dotenv()
    api_key=str(uuid4())
    print(f'Generated API key: {api_key}')

    root_directory=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
    env_file_path=os.path.join(root_directory,'.env')

    if not os.path.isfile(env_file_path):
        open(env_file_path,'x').close()


    existing_keys=os.getenv('API_KEY','')

    if existing_keys:
        existing_keys=existing_keys.strip(', ')
        new_keys=f"{existing_keys},{api_key}" if existing_keys else api_key
    else:
        new_keys=api_key

    set_key(env_file_path,'API_KEYS',new_keys)
    print(f"API Keys Updated: {new_keys}")



save_api_key()