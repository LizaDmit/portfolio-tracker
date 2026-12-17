import httpx

def fetch_fx(day):

    url = f"https://api.frankfurter.dev/v1/{day}"
    params = {"base": "EUR", "symbols": "USD,HKD"}  

    response = httpx.get(url, params=params, follow_redirects=True, timeout=10)
    response.raise_for_status() 
    data = response.json() 
    data_new = []     

    for currency, rate in data["rates"].items():
        data_new.append((data["date"], data["base"], currency, rate))

    return data_new

def main():
    print(fetch_fx("2026-12-10"))

if __name__ == "__main__":
    main()