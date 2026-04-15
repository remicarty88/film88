from HdRezkaApi.search import HdRezkaSearch
import json

ORIGIN = "https://hdrezka.ag/"
try:
    search_results = HdRezkaSearch(ORIGIN)("астрал")
    print(f"Type: {type(search_results)}")
    if search_results:
        print(f"First item: {search_results[0]}")
        print(f"Item type: {type(search_results[0])}")
except Exception as e:
    print(f"Error: {e}")
