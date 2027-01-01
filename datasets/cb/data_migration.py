import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text

'''
пробегаемся по всем директориям +
открываем все файлы .csv +
переименовываем колонки в df[["value", "period", "category"]] +
данные оттуда записываем в соответствующие таблицы БД df.to_sql(..., if_exists="append", index=False)+ 
рапортуем об успехе + 
'''

def migrate_from_csv_to_db(root, tablename):
    for file_path in root.rglob("*.csv"):
        if file_path.is_file():
            df = pd.read_csv(file_path, encoding = 'utf-8')
            df.columns = ['value', 'period', 'category']
            df.to_sql(
                name=tablename,
                con=engine,
                if_exists="append",
                index=False,
                chunksize=1000,
                method="multi",)
    

engine = create_engine("sqlite:///database.db", echo=False)

with engine.begin() as eng:
    eng.execute(text("DELETE FROM credit"))
    eng.execute(text("DELETE FROM credit_debt"))
    eng.execute(text("DELETE FROM credit_overdue_debt"))
    eng.execute(text("DELETE FROM deposit"))
    eng.execute(text("DELETE FROM mortgage"))
    print("Таблицы очищены")

root = Path.cwd() / "credit"    
migrate_from_csv_to_db(root, 'credit')


root = Path.cwd() / "credit_debt"
migrate_from_csv_to_db(root, 'credit_debt')

root = Path.cwd() / "credit_overdue_debt"
migrate_from_csv_to_db(root, 'credit_overdue_debt')


root = Path.cwd() / "deposit"
migrate_from_csv_to_db(root, 'deposit')


root = Path.cwd() / "mortgage"
migrate_from_csv_to_db(root, 'mortgage')


print('Данные из всех папок успешно мигрировали')


        
