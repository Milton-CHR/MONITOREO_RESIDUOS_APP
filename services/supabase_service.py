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

    return response.status_code


# =========================================
# GET REPORTES
# =========================================

def get_reports():

    url = (
        f"{SUPABASE_URL}/rest/v1/reporte"
    )

    response = requests.get(
        url,
        headers=headers
    )

    if response.status_code != 200:
        return []

    return response.json()


# =========================================
# GET UBICACIONES
# =========================================

def get_locations():

    url = (
        f"{SUPABASE_URL}/rest/v1/ubicacion"
    )

    response = requests.get(
        url,
        headers=headers
    )

    if response.status_code != 200:
        return []

    return response.json()


# =========================================
# GET ZONAS
# =========================================

def get_zones():

    url = (
        f"{SUPABASE_URL}/rest/v1/zona"
    )

    response = requests.get(
        url,
        headers=headers
    )

    if response.status_code != 200:
        return []

    return response.json()


# =========================================
# REPORTES POR ESTADO
# =========================================

def reports_by_status():

    reports = get_reports()

    result = {}

    for report in reports:

        estado = report["estado_servicio"]

        result[estado] = (
            result.get(estado, 0) + 1
        )

    return result


# =========================================
# TOP ZONAS
# =========================================

def top_zones():

    reports = get_reports()
    locations = get_locations()
    zones = get_zones()

    location_zone = {}

    for location in locations:

        location_zone[
            location["id_ubicacion"]
        ] = location["id_zona"]

    zone_names = {}

    for zone in zones:

        zone_names[
            zone["id_zona"]
        ] = zone["nombre"]

    result = {}

    for report in reports:

        zone_id = location_zone.get(
            report["id_ubicacion"]
        )

        zone_name = zone_names.get(
            zone_id,
            "Desconocida"
        )

        result[zone_name] = (
            result.get(zone_name, 0) + 1
        )

    return result


# =========================================
# ULTIMOS REPORTES
# =========================================

def recent_reports(limit=10):

    reports = get_reports()

    reports.sort(

        key=lambda r:
        r["fecha_reporte"],

        reverse=True
    )

    return reports[:limit]


# =========================================
# TOTAL REPORTES
# =========================================

def total_reports():

    return len(
        get_reports()
    )


# =========================================
# ESTADO MAS FRECUENTE
# =========================================

def most_common_status():

    data = reports_by_status()

    if not data:
        return "Sin datos"

    return max(
        data,
        key=data.get
    )


# =========================================
# ZONA MAS CRITICA
# =========================================

def most_critical_zone():

    data = top_zones()

    if not data:
        return "Sin datos"

    return max(
        data,
        key=data.get
    )

# =========================================
# REPORTES DE HOY
# =========================================

def reports_today():

    reports = get_reports()

    total = 0

    for report in reports:

        fecha = report.get(
            "fecha_reporte",
            ""
        )

        if fecha.startswith("2026-"):
            pass

    from datetime import datetime

    today = datetime.now().date()

    for report in reports:

        fecha_texto = report.get(
            "fecha_reporte",
            ""
        )

        try:

            fecha = (
                datetime
                .fromisoformat(
                    fecha_texto.replace(
                        "Z",
                        "+00:00"
                    )
                )
                .date()
            )

            if fecha == today:

                total += 1

        except:

            pass

    return total

# =========================================
# DATOS GRAFICOS
# =========================================

def chart_data():

    estados = reports_by_status()

    acumulacion = estados.get(
        "acumulacion_detectada",
        0
    )

    no_recolectado = estados.get(
        "no_recolectado",
        0
    )

    retrasado = estados.get(
        "retrasado",
        0
    )

    return {

        "acumulacion":
            acumulacion,

        "no_recolectado":
            no_recolectado,

        "retrasado":
            retrasado
    }