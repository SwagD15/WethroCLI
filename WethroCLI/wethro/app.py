import requests
import typer
from InquirerPy import inquirer
from InquirerPy.base.control import Choice
from rich import print
from rich.console import Console
from rich.table import Table
from rich import box
from rich.panel import Panel

app = typer.Typer()
console = Console()

WEATHER_CODES = {
    0: ("☀️", "Clear sky"),
    1: ("🌤️", "Mainly clear"),
    2: ("⛅", "Partly cloudy"),
    3: ("☁️", "Overcast"),
    45: ("🌁", "Foggy"),
    48: ("🌫️", "Rime fog"),
    51: ("🌦️", "Light drizzle"),
    53: ("🌦️", "Moderate drizzle"),
    55: ("🌧️", "Dense drizzle"),
    61: ("🌧️", "Slight rain"),
    63: ("🌧️", "Moderate rain"),
    65: ("🌧️", "Heavy rain"),
    66: ("🌨️", "Light freezing rain"),
    67: ("🌨️", "Heavy freezing rain"),
    71: ("❄️", "Slight snow"),
    73: ("❄️", "Moderate snow"),
    75: ("❄️", "Heavy snow"),
    77: ("☃️", "Snow grains"),
    80: ("🌦️", "Slight showers"),
    81: ("🌧️", "Moderate showers"),
    82: ("⛈️", "Violent showers"),
    85: ("🌨️", "Slight snow showers"),
    86: ("🌨️", "Heavy snow showers"),
    95: ("⛈️", "Thunderstorm"),
    96: ("⛈️", "Thunderstorm + hail"),
    99: ("⛈️", "Thunderstorm + heavy hail"),
}

def wind_direction_arrow(degrees: float) -> str:
    directions = ["↑N", "↗NE", "→E", "↘SE", "↓S", "↙SW", "←W", "↖NW"]
    return directions[round(degrees / 45) % 8]

def getsetWeathercode(code: int)-> tuple[str, str]:
    return WEATHER_CODES.get(code,("❓", "Unknown"))

def get_coordinates(city, country):
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": city, "country": country, "count": 1}
    res = requests.get(geo_url, params=params)
    res.raise_for_status()
    return res.json()["results"][0]["latitude"], res.json()["results"][0]["longitude"]
def get_weather(lat, lon, Units, wUnit):

    weather_url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True,
        "daily": ["temperature_2m_max", "temperature_2m_min"],
        "temperature_unit": Units,
        "windspeed_unit": wUnit,
        "timezone": "auto",

    }
    res = requests.get(weather_url, params=params)
    res.raise_for_status()
    return res.json()

@app.command()
def getCCnames( city : str=typer.Option(..., prompt=True),
            country: str = typer.Option(..., prompt=True)
):
  Units = inquirer.select(
        message="Select Unit for Temperature:",
        choices=[
            Choice("celsius", name="Metric"),
            Choice("fahrenheit", name="Imperial"),
            
        ],

    ).execute()
  wUnit = "kmh" if Units == "celsius" else "mph"
  with console.status("[bold green]Fetching weather data...", spinner="dots"):
   lat, lon = get_coordinates(city, country)
#   print("Coordinates:", lat, lon)
   weather = get_weather(lat, lon, Units,wUnit) 
  wcode = weather["current_weather"]["weathercode"]
  widee = weather["current_weather"]["winddirection"]
  emoji, description = getsetWeathercode(wcode)
  winddire = wind_direction_arrow(widee)
  tem_wD = weather["daily"]

  table = Table(title="Weekly Weather Forecast", box=box.ROUNDED)

  table.add_column("Date", style="pale_turquoise1")
  table.add_column("Max Temp", style="orange1", justify= "center" )
  table.add_column("Min Temp", style="cyan1",justify= "center" )

  for i in range(len(tem_wD["time"])):
    table.add_row(
        tem_wD["time"][i],
        f"{tem_wD['temperature_2m_max'][i]}",
        f"{tem_wD['temperature_2m_min'][i]}",
        
    )

  curTime = "Is 🌅 Day Time" if weather["current_weather"]["is_day"] == 1 else "its 🌌 Night Time"
  Tsymbol = "°C" if Units == "celsius" else "°F"
  Wsymbol = "Kmh" if wUnit == "kmh" else "Mph"
  tempw = weather["current_weather"]["temperature"]
  if tempw >= 35:
      temp_color = "orange_red1"
  elif tempw >= 20:
      temp_color = "gold1"
  else:
      temp_color = "turquoise2"
#   print("Current Temp:", weather["current_weather"]["temperature"], Tsymbol)
#   print("Current Wind speed:", weather["current_weather"]["windspeed"], Wsymbol)
#   print("Wind Direction:",winddire)
#   print("Weather Condition:",emoji,"",description)
#   print("Day or Night :",curTime)
#   print("")
  
  content = f"""
            [bold bright_white]{city.upper()},{country.upper()}[/]
[pale_turquoise1]🌡  Current Temp:[/] [{temp_color}]{tempw} {Tsymbol}[/]
[pale_turquoise1]💨 Current Wind Speed:[/] [spring_green1]{weather["current_weather"]["windspeed"]} {Wsymbol}[/]
[pale_turquoise1]🧭 Wind Direction:[/] [medium_spring_green]{winddire}[/]
[pale_turquoise1]🌤  Weather Condition:[/] [wheat1]{emoji}  {description}[/]
[pale_turquoise1]🕒 Day or Night:[/] [deep_sky_blue1]{curTime}[/]
"""
  panel = Panel(content, title="Weather Report", expand=False, border_style="light_cyan1")

  console.print(panel)
  console.print(table)
  
def main():
    app()

if __name__ == "__main__":
    main()