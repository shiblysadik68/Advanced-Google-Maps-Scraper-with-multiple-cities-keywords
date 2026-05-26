# 🗺️ Advanced Google Maps Scraper

> Automatically scrape Google Maps business data for **multiple cities & keywords** at once.

---

## ✨ Features

- 🏙️ **Multiple Cities** — Search across many cities in one run
- 🔍 **Multiple Keywords** — Use multiple search terms simultaneously
- 🔄 **Auto Combinations** — Automatically searches every city × keyword pair
- 📊 **Rich Data Output** — Extracts 7 data fields per business
- 💾 **Auto CSV Export** — Saves results automatically per search

---

## 📦 Output Data

| Field | Description |
|-------|-------------|
| Name | Business name |
| Rating | Google Maps rating |
| Address | Full address |
| Phone | Phone number |
| Website | Business website URL |
| City | Search city |
| Keyword | Search keyword used |

---

## 🚀 How to Use

### 1. Install dependencies
```bash
pip install selenium pandas
```

### 2. Run the scraper
```bash
python google_map_sraper.py
```

### 3. Enter your inputs
```
Enter cities name: Dhaka; Chittagong; Sylhet
Enter search query: restaurant, hotel
```

### 4. Results saved automatically
```
✅ restaurant_in_Dhaka.csv
✅ hotel_in_Dhaka.csv
✅ restaurant_in_Chittagong.csv
...
```

---

## 📊 Example Output

```
Name,Rating,Address,Phone,Website,City,Keyword
Hotel ABC,4.5,"Mirpur Rd, Dhaka 1216",01711-000000,https://abc.com,Dhaka,hotel
Restaurant XYZ,4.2,"GEC Circle, Chattogram",01800-000000,N/A,Chittagong,restaurant
```

---

## 🏗️ Project Structure

```
Advanced-Google-Maps-Scraper/
│
├── google_map_sraper.py   ← Main scraper
├── README.md              ← Documentation
│
└── output/
    └── results.csv        ← Output data (auto-generated)
```

---

## ⚙️ Requirements

- Python 3.x
- Google Chrome
- ChromeDriver (matching your Chrome version)
- selenium
- pandas

---

## 👤 Author

**Shibly Sadik**
- GitHub: [shiblysadik68](https://github.com/shiblysadik68)
- LinkedIn: [shibly-sadik](https://www.linkedin.com/in/shibly-sadik-0bbb59129/)

---

## 🔗 Related Projects

- [Google-Maps-Scraper](https://github.com/shiblysadik68/Google-Maps-Scraper) — Basic version
- [books-web-scraper](https://github.com/shiblysadik68/books-web-scraper) — Books scraper
