import os
from dotenv import load_dotenv
load_dotenv()

DB_DETAILS = {
    'dev' : {
        'SOURCE_DB':{
            'DB_TYPE': 'mysql',
            'DB_HOST': '192.168.1.5',
            'DB_NAME': 'retail_db',
            'DB_USER': os.environ.get('SOURCE_DB_USER'),
            'DB_PASS': os.environ.get('SOURCE_DB_PASS'),
        },
        'TARGET_DB':{
            'DB_TYPE': 'postgres',
            'DB_HOST': '192.168.1.5',
            'DB_NAME': 'retail_db',
            'DB_USER': os.environ.get('TARGET_DB_USER'),
            'DB_PASS': os.environ.get('TARGET_DB_PASS'),
        }
    },
}
#18:51 (video timestamp)
