import requests
import pandas as pd
from bs4 import BeautifulSoup
from src.utils import log_progress

def extract(url, table_attribs=None):
    ''' Extracts bank data from the web page and returns a DataFrame '''
    if table_attribs is None:
        table_attribs = ["Name", "MC_USD_Billion"]
        
    page = requests.get(url)
    data = page.text
    df = pd.DataFrame(columns=table_attribs)
    
    soup = BeautifulSoup(data, 'html.parser')
    tables = soup.find_all('tbody')    
    rows = tables[0].find_all('tr')
    
    for row in rows[1:]:
        col = row.find_all('td')
        if len(col) != 0:
            name = col[1].text.strip()
            mc_val = col[2].text.rstrip('\n').strip().replace(',', '')
            
            if mc_val:
                data_dict = {
                    "Name": name, 
                    "MC_USD_Billion": float(mc_val)
                } 
                df = pd.concat([df, pd.DataFrame([data_dict])], ignore_index=True)
    
    log_progress("Data extraction complete. Initiating Transformation process")
    return df