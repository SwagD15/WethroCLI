# 🌤️ Wethro


<p align="center"> <b>A beautiful, terminal-native weather CLI built with modern Python tooling and powered by Open-Meteo.</b> </p> <p align="center"> <img src="https://img.shields.io/badge/python-3.10%2B-blue.svg" /> <img src="https://img.shields.io/badge/license-GPLv3-green.svg" /> <img src="https://img.shields.io/badge/framework-Typer-ff69b4" /> <img src="https://img.shields.io/badge/ui-Rich-orange" /> <img src="https://img.shields.io/badge/status-Active-success" /> </p>


**Wethro** is a modern Python weather CLI tool that delivers real-time weather data and weekly forecasts directly in your terminal. Powered by the [Open-Meteo API](https://open-meteo.com/) and built with **Typer** and **Rich**, it combines API integration, clean project architecture, and rich command-line UI design in one lightweight application.
---
## 📚 Table of Contents

* [✨ Features](#-features)
* [📦 Installation (Local Development)](#-installation-local-development)
* [🚀 Usage](#-usage)
* [🛠️ Built With](#-built-with)
* [🧠 How It Works](#-how-it-works)
* [📌 Requirements](#-requirements)
* [📄 License](#-license)
* [🙌 Why I Built This](#-why-i-built-this)
* [👨‍💻 Author](#-author)
---
Demos:
![CLI Demo](/Images/Demo1.gif)
and like this:
![CLI Demo](/Images/Demo2.gif)

---

## ✨ Features

- 🌡 Current temperature display
    
- 💨 Wind speed and direction (with arrow indicators)
    
- 🌤 Weather condition with emoji mapping
    
- 🌅 Day/Night detection
    
- 📅 7-day temperature forecast table
    
- 🎨 Beautiful terminal UI using Rich
    
- 🌍 Geocoding support via city & country
    
- ⚡ Fast and lightweight
    

---

## 📦 Installation (Local Development)

Clone the repository:

```bash
git clone https://github.com/SwagD15/WethroCLI.git
cd wethro
```

Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows
```

Install in editable mode:

```bash
pip install -e .
```

Now you can run:

```bash
wethro --city london --country uk 
```

---

## 🚀 Usage

### Basic Usage

```bash
wethro --city [CityName] --country [CountryName] 
```
> [!TIP]
> You can also provide the full name of a country, such as UnitedKingdom or Japan etc. , in the --country flag in the terminal.


You’ll be prompted to select:

- Metric (°C, km/h)
    
- Imperial (°F, mph)
    
```bash
wethro --help    # also available
```

---

## 🛠️ Built With

- 🐍 Python 3.10+
    
- ⚡ Typer (CLI framework)
    
- 🎨 Rich (terminal formatting)
    
- 📡 Requests (HTTP client)
    
- 🌍 Open-Meteo API (weather data)
    
- 🧭 Open-Meteo Geocoding API
    
---

## 🧠 How It Works

1. Converts city + country into latitude/longitude via Open-Meteo Geocoding API.
    
2. Fetches:
    
    - Current weather
        
    - Daily temperature forecast
        
3. Maps weather codes to emojis.
    
4. Displays formatted output using Rich panels and tables.
    

---

## 📌 Requirements

- Python 3.10 or higher
    
- Internet connection (to fetch weather data)
    

---

## 📄 License

This project is licensed under the GPLv3 License.

---

## 🙌 Why I Built This

This project was built to:

- Practice CLI application development
    
- Learn modern Python packaging (`pyproject.toml`)
    
- Work with third-party APIs
    
- Improve terminal UI design

- It reflects practical backend engineering skills applied in a user-facing CLI tool.    
---

## 👨‍💻 Author

SwagD15  
GitHub: [https://github.com/SwagD15](https://github.com/SwagD15)

---

## ⭐ If You Like It

Consider giving the repository a star!