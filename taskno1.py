import requests from concurrent.futures import ThreadPoolExecutor, as_completed import time from urllib.parse import urlparse import os  
  
# Default sample URLs (you can replace them or input your own when prompted) SAMPLE_URLS = [  
"https://google.com",  
    "https://www.wikipedia.org",  
    "https://www.python.org",     
"https://httpbin.org/html",  
    "https://www.bing.com"  
]  
  
def safe_filename_from_url(url, idx):  
    """Create a safe filename from URL (fallback to indexed name)."""     try:  
        p = urlparse(url)  
        # use netloc + path, replace non-file chars      name = (p.netloc + p.path).strip("/").replace("/", "_")  
       if not name:  
            name = f"file_{idx}"         
return f"{name}.html"     except Exception:  
        return f"file_{idx}.html"  
  
def download_and_save(url, idx, timeout=15):  
    """Download a URL and save to a file; returns (idx, url, filename, size, duration, error)."""     start = time.perf_counter()     filename = safe_filename_from_url(url, idx)     try:  
        resp = requests.get(url, stream=True, timeout=timeout)         resp.raise_for_status()  
        # ensure output directory exists         
os.makedirs("downloads", exist_ok=True)         path = os.path.join("downloads", filename)         total_bytes = 0         with open(path, "wb") as f:             for chunk in resp.iter_content(chunk_size=8192):                 if chunk:  
                    f.write(chunk)                     
total_bytes += len(chunk)         duration = time.perf_counter() - start         return (idx, url, path, total_bytes, duration, None)     except Exception as e:  
        duration = time.perf_counter() - start         return (idx, url, None, 0, duration, str(e))  
  
def main():     print("Enter 5 URLs (press Enter to use 
defaults):")     urls = []     for i in range(5):          u = input(f"URL {i+1}: ").strip()         if not u:  
            urls = SAMPLE_URLS             
print("Using sample URLs.")  
            break         
urls.append(u)  
  
    if len(urls) != 5:  
    # if user entered fewer than 5 non-empty lines, fill remaining from sample         for i in range(len(urls), 5):              urls.append(SAMPLE_URLS[i])  
  
    # Start timed download using ThreadPoolExecutor     start_total 
= time.perf_counter()  
    results = []  
with ThreadPoolExecutor(max_workers=5) as ex:  
       futures = {ex.submit(download_and_save, url, idx+1): (idx+1, url) for idx,  url in enumerate(urls)}         for fut in as_completed(futures):             results.append(fut.result())     total_time = time.perf_counter() - start_total  
  
    # Print results     print("\n--- Download results ---")     for idx, url, path, size, dur, err in sorted(results, key=lambda x: x[0]):         if err:              print(f"{idx:>2}. {url}  -> ERROR after {dur:.2f}s: {err}")         else:  
            print(f"{idx:>2}. {url}  -> saved '{path}' ({size} bytes) in {dur:.2f}s")  
  
    print(f"\nTotal elapsed time to download & save all files: {total_time:.2f} 
seconds")     print("Files saved in the 'downloads' folder.")  
  
if __name__ == "__main__":  
    main()  
