import time
from datetime import datetime
from urllib.parse import urlparse
import requests
import pandas as pd

# Официальное API Hacker News 
API_URL = "https://hacker-news.firebaseio.com/v0"
OUTPUT_FILE = "dataset.csv"
COLLECTED_AT = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
SOURCE_URL = "https://news.ycombinator.com"

def main():
    print("Запрос к API Hacker News...")
    
    # 1. Получаем список ID топовых новостей 
    resp = requests.get(f"{API_URL}/topstories.json", timeout=15)
    resp.raise_for_status()
    story_ids = resp.json()[:125]
    
    all_stories = []
    
    # 2. Проходим по каждой новости и вытаскиваем данные
    for rank, story_id in enumerate(story_ids, start=1):
        item_resp = requests.get(f"{API_URL}/item/{story_id}.json", timeout=15)
        if item_resp.status_code != 200:
            continue
            
        item = item_resp.json()
        if not item or item.get("type") != "story":
            continue
            
        title = item.get("title", "")
        url = item.get("url", "")
        
        # Вычисляем домен
        if url:
            domain = urlparse(url).netloc
        else:
            domain = "news.ycombinator.com"
            
        all_stories.append({
            "rank": rank,
            "title": title,
            "domain": domain,
            "score": item.get("score", 0),
            "author": item.get("by", ""),
            "comments": item.get("descendants", 0),
            "title_length": len(title),    # Вычисленный признак 
            "collected_at": COLLECTED_AT,  # Дата сбора 
            "source_url": SOURCE_URL       # Адрес источника 
        })
        
        time.sleep(0.05) # Небольшая пауза, чтобы не нагружать API
        
        if rank % 25 == 0:
            print(f"  Собрано {rank} записей...")

    # 3. Сохраняем в CSV через pandas 
    df = pd.DataFrame(all_stories)
    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")
    
    print(f"\nУспех! Сохранено {len(df)} записей в {OUTPUT_FILE}")

if __name__ == "__main__":
    main()