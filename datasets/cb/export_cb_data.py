from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import requests
import pandas as pd
import json
from fastapi.responses import FileResponse, HTMLResponse
from parse_json import parse_to_csv, write_raw_json, create_graphic
import os
from pathlib import Path
'''
ендпоинты для получения данных с сайта ЦБ РФ
'''

#нужно будет поменять 2026 на текущий год
def is_data_fetched(path, y1,y2):
    print(path)
    if os.path.exists(path): #or y1 == 2026 or y2 == 2026:
        return True
    else:
        return False
    
    
app = FastAPI()
BASE_DIR = Path(__file__).resolve().parent
DEPOSIT_DIR = BASE_DIR / "deposit"
PUBLIC_DIR = BASE_DIR / "public"

MORT_DIR = BASE_DIR / "mortgage"
CREDIT_DIR = BASE_DIR / "credit"
CREDIT_DEBT_DIR = BASE_DIR / "credit_debt"
CREDIT_OVERDUE_DEBT_DIR = BASE_DIR / "credit_overdue_debt"

@app.get('/deposit/{y1}/{y2}')
def export_deposit_interest(y1: int, y2: int):
    DEPOSIT_DIR.mkdir(parents=True, exist_ok=True)
    
    csv_path = DEPOSIT_DIR / f'from_{y1}_to_{y2}.csv'
    json_path = DEPOSIT_DIR / f'from_{y1}_to_{y2}.json'
    index_path = PUBLIC_DIR / 'index.html'
    
    # Проверяем именно наличие итогового CSV-файла
    if not csv_path.exists():
        req = requests.get(
            f'https://www.cbr.ru/dataservice/data?y1={y1}&y2={y2}&publicationId=18&datasetId=37&measureId=2'
        )
        print(req.status_code)
        print(write_raw_json(str(json_path), req))
        print(parse_to_csv(str(json_path))) 
    else:
        print('Данные уже есть! открываю локальную копию')

    html_chart = create_graphic(str(csv_path))
    return HTMLResponse(content=html_chart)
        

#2) Средневзвешенная ставка по ипотечным жилищным кредитам, предоставленным физическим лицам-резидентам
#https://www.cbr.ru/dataservice/data?y1=2026&y2=2026&publicationId=14&datasetId=29&measureId=
@app.get('/mort/{y1}/{y2}')
def export_mortgage_interest(y1:int, y2:int):
    MORT_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = MORT_DIR / f'from_{y1}_to_{y2}.csv'
    json_path = MORT_DIR / f'from_{y1}_to_{y2}.json'
    index_path = PUBLIC_DIR / 'index.html'
    
    # Проверяем именно наличие итогового CSV-файла
    if not csv_path.exists():
        req = requests.get(f'https://www.cbr.ru/dataservice/data?y1={y1}&y2={y2}&publicationId=14&datasetId=29&measureId=')
        print(req.status_code)
        print(write_raw_json(str(json_path), req))
        print(parse_to_csv(str(json_path))) 
    else:
        print('Данные уже есть! открываю локальную копию')

    html_chart = create_graphic(str(csv_path))
    return HTMLResponse(content=html_chart)
     
        
    

#3) Средневзвешенные процентные ставки по кредитам, предоставленным кредитными организациями физическим лицам
#https://www.cbr.ru/dataservice/data?y1=2026&y2=2026&publicationId=14&datasetId=27&measureId=2
@app.get('/credit/{y1}/{y2}')
def export_credit_interest(y1:int, y2:int):
    CREDIT_DIR.mkdir(parents=True, exist_ok=True)
    
    csv_path = CREDIT_DIR / f'from_{y1}_to_{y2}.csv'
    json_path = CREDIT_DIR / f'from_{y1}_to_{y2}.json'
    index_path = PUBLIC_DIR / 'index.html'
    
    # Проверяем именно наличие итогового CSV-файла
    if not csv_path.exists():
        req = requests.get(f'https://www.cbr.ru/dataservice/data?y1={y1}&y2={y2}&publicationId=14&datasetId=27&measureId=2')
        print(req.status_code)
        print(write_raw_json(str(json_path), req))
        print(parse_to_csv(str(json_path))) 
    else:
        print('Данные уже есть! открываю локальную копию')

    html_chart = create_graphic(str(csv_path))
    return HTMLResponse(content=html_chart)
        


#4) Задолженность по кредитам, предоставленным физическим лицам-резидентам
#https://www.cbr.ru/dataservice/data?y1=2026&y2=2026&publicationId=20&datasetId=42&measureId=22
@app.get('/credit_debt/{y1}/{y2}')
def export_credit_debt(y1:int, y2:int):
    CREDIT_DEBT_DIR.mkdir(parents=True, exist_ok=True)
    
    csv_path = CREDIT_DEBT_DIR / f'from_{y1}_to_{y2}.csv'
    json_path = CREDIT_DEBT_DIR / f'from_{y1}_to_{y2}.json'
    index_path = PUBLIC_DIR / 'index.html'
    
    # Проверяем именно наличие итогового CSV-файла
    if not csv_path.exists():
        req = requests.get(f'https://www.cbr.ru/dataservice/data?y1={y1}&y2={y2}&publicationId=20&datasetId=42&measureId=22')
        print(req.status_code)
        print(write_raw_json(str(json_path), req))
        print(parse_to_csv(str(json_path))) 
    else:
        print('Данные уже есть! открываю локальную копию')

    html_chart = create_graphic(str(csv_path))
    return HTMLResponse(content=html_chart)
        

#41) Просроченная задолженность по кредитам, предоставленным физическим лицам-резидентам
#https://www.cbr.ru/dataservice/data?y1=2026&y2=2026&publicationId=20&datasetId=43&measureId=22
@app.get('/credit_overdue_debt/{y1}/{y2}')
def export_credit_overdue_debt(y1:int,y2:int):
    CREDIT_OVERDUE_DEBT_DIR.mkdir(parents=True, exist_ok=True)
    
    csv_path = CREDIT_OVERDUE_DEBT_DIR / f'from_{y1}_to_{y2}.csv'
    json_path = CREDIT_OVERDUE_DEBT_DIR / f'from_{y1}_to_{y2}.json'
    index_path = PUBLIC_DIR / 'index.html'
    
    # Проверяем именно наличие итогового CSV-файла
    if not csv_path.exists():
        req = requests.get(f'https://www.cbr.ru/dataservice/data?y1={y1}&y2={y2}&publicationId=20&datasetId=43&measureId=22')
        print(req.status_code)
        print(write_raw_json(str(json_path), req))
        print(parse_to_csv(str(json_path))) 
    else:
        print('Данные уже есть! открываю локальную копию')

    html_chart = create_graphic(str(csv_path))
    return HTMLResponse(content=html_chart)

        

#установка главной страницы приложения
#потом переписать через явной енпоинт / и явную отдачу файла
#и впредь не смей монтировать каталоги с heml страницами
#монтируй только ресурсы(звуки, стили ,нюдсы и тд)
app.mount('/', StaticFiles(directory='public', html=True), name = 'static')
