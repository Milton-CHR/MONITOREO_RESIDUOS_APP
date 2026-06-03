from datetime import datetime


def get_current_datetime():

    now = datetime.now()

    return {
        "fecha": now.strftime("%d/%m/%Y"),
        "hora": now.strftime("%H:%M:%S")
    }