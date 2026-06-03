import requests

# =========================================

# SUPABASE CONFIG

# =========================================

SUPABASE_URL = (
"https://jwujaeomaovohjbdcbqg.supabase.co"
)

SUPABASE_KEY = (
"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imp3dWphZW9tYW92b2hqYmRjYnFnIiwicm9sZSI6ImFub24iLCJpYXQiOjE3Nzk5MzUwMTAsImV4cCI6MjA5NTUxMTAxMH0.K9sya_NUevwqPPqW8s_tvFhCjUJfYVSRj2bZJRc_RWw"
)

# =========================================

# HEADERS

# =========================================

headers = {


"apikey": SUPABASE_KEY,

"Authorization":
    f"Bearer {SUPABASE_KEY}",

"Content-Type":
    "application/json",

"Prefer":
    "return=representation"


}

# =========================================

# INSERT UBICACION

# =========================================

def insert_location(data):

    
    url = (
        f"{SUPABASE_URL}/rest/v1/ubicacion"
    )

    response = requests.post(

        url,

        json=data,

        headers=headers
    )

    if response.status_code not in [200, 201]:

        print(response.text)

        return None

    result = response.json()

    return result[0]["id_ubicacion"]
    

    # =========================================

    # INSERT REPORTE

    # =========================================

def insert_report(data):

    
    url = (
        f"{SUPABASE_URL}/rest/v1/reporte"
    )

    response = requests.post(

        url,

        json=data,

        headers=headers
    )

    print(response.text)

    return response.status_code

