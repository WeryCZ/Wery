import json
import urllib.request
from datetime import datetime

# Tvoje uživatelské jméno nebo ID na Modrinthu (uprav podle svého profilu na Modrinthu)
MODRINTH_USER = "w2kbDLs3" 
OUTPUT_FILE = "news.json"

# Pevné/manuální novinky pro Farming Simulator (které nemají veřejné API)
# Jakmile vyjde novinka na Modrinthu, automaticky se zařadí na začátek před tyto položky.
MANUAL_FS_NEWS = [
    {
        "title": "W.I.P ZTS UŘ II.",
        "url": "https://www.kingmods.net/en/fs25/work-in-progress/1488/zts-ur-ii",
        "img": "ZTS UR II.jpg",
        "alt": "ZTS UR II",
        "date": "2026-01-15T12:00:00Z"
    },
    {
        "title": "Switchable Bale Wrappers For Balers 1.0.0.1",
        "url": "https://www.farming-simulator.com/mod.php?mod_id=303862&title=fs2025",
        "img": "SBWB.jpg",
        "alt": "Switchable Bale Wrappers For Balers",
        "date": "2026-01-10T12:00:00Z"
    }
]

def fetch_modrinth_projects():
    url = f"https://api.modrinth.com/v2/user/{MODRINTH_USER}/projects"
    req = urllib.request.Request(url, headers={'User-Agent': 'WeryWebsiteUpdater/1.0'})
    news_items = []
    
    try:
        with urllib.request.urlopen(req) as response:
            projects = json.loads(response.read().decode())
            for proj in projects:
                # Získání nejnovější verze projektu
                ver_url = f"https://api.modrinth.com/v2/project/{proj['id']}/version"
                ver_req = urllib.request.Request(ver_url, headers={'User-Agent': 'WeryWebsiteUpdater/1.0'})
                with urllib.request.urlopen(ver_req) as ver_resp:
                    versions = json.loads(ver_resp.read().decode())
                    if versions:
                        latest = versions[0]
                        news_items.append({
                            "title": f"{proj['title']} {latest['version_number']}",
                            "url": f"https://modrinth.com/{proj['project_type']}/{proj['slug']}/version/{latest['id']}",
                            "img": proj.get("icon_url") or "favicon.png",
                            "alt": f"{proj['title']} icon",
                            "date": latest["date_published"]
                        })
    except Exception as e:
        print(f"Chyba při komunikaci s Modrinth API: {e}")
        
    return news_items

def main():
    modrinth_news = fetch_modrinth_projects()
    all_news = modrinth_news + MANUAL_FS_NEWS
    
    # Seřazení od nejnovějšího po nejstarší podle data vydání
    all_news.sort(key=lambda x: x.get("date", ""), reverse=True)
    
    # Ponecháme 4 nejnovější položky pro hlavní stránku
    top_news = all_news[:4]
    
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(top_news, f, ensure_ascii=False, indent=4)
    print("Soubor news.json byl úspěšně aktualizován.")

if __name__ == "__main__":
    main()
