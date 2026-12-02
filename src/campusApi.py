import requests
import datetime
from typing import Optional

class CampusAPI:
    def __init__(self,) -> None:
        self.base_url = "https://api.aws.york.ac.uk/what-is-on/prod/v2/calendar/year/"

    def current_academic_year(self):
        date = datetime.datetime.now()
        month = date.month
        year = date.year
        # Adjust year if the month is before September
        if month < 9:
            year -= 1
        return f"{year}-{str(year+1)[2:]}" # Will break if the year is 2100 or later, but I don't plan on living that long

    def api_call(self, url: Optional[str] = None):
        if url is None:
            url = f"{self.base_url}{self.current_academic_year()}"
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for HTTP errors
        return response.json()

if __name__ == "__main__":
    api = CampusAPI()
    print(api.api_call())