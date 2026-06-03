from plyer import gps
from geopy.geocoders import Nominatim


class LocationService:

    latitude = None
    longitude = None

    @classmethod
    def on_location(cls, **kwargs):

        cls.latitude = kwargs.get("lat")
        cls.longitude = kwargs.get("lon")

    @classmethod
    def on_status(cls, stype, status):
        pass

    @classmethod
    def start_gps(cls):

        try:

            gps.configure(
                on_location=cls.on_location,
                on_status=cls.on_status
            )

            gps.start(
                minTime=1000,
                minDistance=1
            )

        except:
            pass

    @classmethod
    def get_coordinates(cls):

        return cls.latitude, cls.longitude

    @classmethod
    def get_address(cls):

        try:

            lat, lon = cls.get_coordinates()

            if lat is None or lon is None:
                return "Direccion no disponible"

            geolocator = Nominatim(
                user_agent="ecoreporta"
            )

            location = geolocator.reverse(
                f"{lat}, {lon}"
            )

            if location:
                return location.address

            return "Direccion no disponible"

        except:
            return "Direccion no disponible"