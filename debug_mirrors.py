import logging
from HdRezkaApi import HdRezkaSession
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MIRRORS = ["https://hdrezka.ag/", "https://rezka.ag/", "https://hdrezka123.com/", "https://hdrezka.me/"]

def debug_search(query):
    for mirror in MIRRORS:
        try:
            logger.info(f"--- Testing Mirror: {mirror} ---")
            session = HdRezkaSession(mirror)
            logger.info(f"Session origin: {session.origin}")
            
            # Тестируем простой поиск
            results = session.search(query)
            
            if results:
                items = []
                if hasattr(results, 'all'):
                    items = results.all
                elif isinstance(results, list):
                    items = results
                
                if items:
                    logger.info(f"SUCCESS! Found {len(items)} items on {mirror}")
                    logger.info(f"First item: {items[0].get('title')} - {items[0].get('url')}")
                    return True
                else:
                    logger.warning(f"Mirror {mirror} returned empty list")
            else:
                logger.warning(f"Mirror {mirror} returned None/False")
                
        except Exception as e:
            logger.error(f"Error on {mirror}: {str(e)}")
        
        time.sleep(1) # Небольшая пауза между тестами
    
    return False

if __name__ == "__main__":
    query = "Астрал"
    found = debug_search(query)
    if not found:
        print("\n!!! ALL MIRRORS FAILED !!!")
        print("Possible reasons:")
        print("1. Your IP is blocked by HDRezka (Cloudflare/DDoS protection)")
        print("2. The library HdRezkaApi needs an update to bypass new protections")
        print("3. HDRezka changed their search endpoint again")
    else:
        print("\nAt least one mirror works!")
