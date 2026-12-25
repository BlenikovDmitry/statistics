from pathlib import Path
import requests
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from parse_json import parse_to_csv, write_raw_json, create_graphic

app = FastAPI()
BASE_DIR = Path(__file__).resolve().parent
PUBLIC_DIR = BASE_DIR / "public"

def process_cbr_request(folder_name: str, url: str, y1: int, y2: int, title: str) -> HTMLResponse:
    target_dir = BASE_DIR / folder_name
    target_dir.mkdir(parents=True, exist_ok=True)
    
    csv_path = target_dir / f'from_{y1}_to_{y2}.csv'
    json_path = target_dir / f'from_{y1}_to_{y2}.json'
    
    if not csv_path.exists():
        req = requests.get(url, timeout=10)
        if req.status_code != 200:
            raise HTTPException(status_code=502, detail=f"Ошибка API ЦБ: {req.status_code}")
        write_raw_json(str(json_path), req)
        parse_to_csv(str(json_path))
        
    html_content = create_graphic(str(csv_path))
    return HTMLResponse(content=html_content)

@app.get('/')
def read_index():
    return FileResponse(PUBLIC_DIR / 'index.html')

@app.get('/deposit/{y1}/{y2}')
def export_deposit_interest(y1: int, y2: int):
    url = f'https://www.cbr.ru/dataservice/data?y1={y1}&y2={y2}&publicationId=18&datasetId=37&measureId=2'
    return process_cbr_request("deposit", url, y1, y2, "Ставки по вкладам физических лиц (% годовых)")

@app.get('/mort/{y1}/{y2}')
def export_mortgage_interest(y1: int, y2: int):
    url = f'https://www.cbr.ru/dataservice/data?y1={y1}&y2={y2}&publicationId=14&datasetId=29&measureId='
    return process_cbr_request("mortgage", url, y1, y2, "Ставки по ипотечным кредитам (% годовых)")

@app.get('/credit/{y1}/{y2}')
def export_credit_interest(y1: int, y2: int):
    url = f'https://www.cbr.ru/dataservice/data?y1={y1}&y2={y2}&publicationId=14&datasetId=27&measureId=2'
    return process_cbr_request("credit", url, y1, y2, "Ставки по кредитам физическим лицам (% годовых)")

@app.get('/credit_debt/{y1}/{y2}')
def export_credit_debt(y1: int, y2: int):
    url = f'https://www.cbr.ru/dataservice/data?y1={y1}&y2={y2}&publicationId=20&datasetId=42&measureId=22'
    return process_cbr_request("credit_debt", url, y1, y2, "Задолженность по кредитам (млн руб.)")

@app.get('/credit_overdue_debt/{y1}/{y2}')
def export_credit_overdue_debt(y1: int, y2: int):
    url = f'https://www.cbr.ru/dataservice/data?y1={y1}&y2={y2}&publicationId=20&datasetId=43&measureId=22'
    return process_cbr_request("credit_overdue_debt", url, y1, y2, "Просроченная задолженность по кредитам (млн руб.)")

# Статику монтируем на отдельный префикс /static, чтобы не перекрывать роуты
app.mount('/static', StaticFiles(directory=str(PUBLIC_DIR)), name='static')
