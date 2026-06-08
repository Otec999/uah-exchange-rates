# 💰 UAH Exchange Rate Viewer

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![NBU API](https://img.shields.io/badge/API-National%20Bank%20of%20Ukraine-orange)](https://bank.gov.ua/)

> **A lightweight Python script** that fetches and displays current exchange rates for the Ukrainian Hryvnia (UAH) using the official National Bank of Ukraine API.
>
> **Легкий Python-скрипт**, який отримує та відображає поточні курси валют для української гривні (UAH) з використанням офіційного API Національного банку України.

---

## 🌟 Features / Можливості

- ✅ Fetches live exchange rates from the **National Bank of Ukraine** official API
- ✅ Отримує актуальні курси валют з офіційного API **Національного банку України**
- ✅ Displays rates for USD, EUR, GBP, PLN, CHF, CZK, TRY, and Gold (XAU)
- ✅ Відображає курси для USD, EUR, GBP, PLN, CHF, CZK, TRY та Золота (XAU)
- ✅ Clean, readable table output in the console
- ✅ Чистий, читабельний вивід у вигляді таблиці в консолі
- ✅ **No external dependencies** — uses only Python standard library
- ✅ **Жодних зовнішніх залежностей** — використовує лише стандартну бібліотеку Python
- ✅ Easy to configure — add/remove currencies in one place
- ✅ Легко налаштовується — додавайте/видаляйте валюти в одному місці

---

## 📋 Table of Contents / Зміст

- [Installation / Встановлення](#installation--встановлення)
- [Usage / Використання](#usage--використання)
- [Example Output / Приклад виводу](#example-output--приклад-виводу)
- [Configuration / Налаштування](#configuration--налаштування)
- [API Reference / Довідка API](#api-reference--довідка-api)
- [Project Structure / Структура проєкту](#project-structure--структура-проєкту)
- [License / Ліцензія](#license--ліцензія)

---

## Installation / Встановлення

### Requirements / Вимоги

- **Python 3.8** or higher / або вище
- Internet connection / підключення до Інтернету

### Steps / Кроки

```bash
# Clone the repository / Клонуйте репозиторій
git clone https://github.com/Otec999/uah-exchange-rates.git
cd uah-exchange-rates

# No pip install needed! / Жодних pip install не потрібно!
# The script uses only Python standard library.
# Скрипт використовує лише стандартну бібліотеку Python.
```

---

## Usage / Використання

### Linux / macOS

```bash
python3 exchange_rates.py
```

### Windows

#### Command Prompt / PowerShell
```powershell
python exchange_rates.py
```

#### Batch file (double-click)
Just double-click `run.bat`.

---

## Example Output / Приклад виводу

```
  Fetching exchange rates from NBU...

====================================================================
  UAH EXCHANGE RATES  |  National Bank of Ukraine
  Date: 08.06.2026
====================================================================
  Currency             Code   Rate (UAH)
  -------------------- ------ ---------------
  US Dollar            USD    44.3583
  Euro                 EUR    51.6375
  British Pound        GBP    59.7462
  Polish Zloty         PLN    12.1967
  Swiss Franc          CHF    56.2851
  Czech Koruna         CZK    2.1371
  Turkish Lira         TRY    0.9625
  Gold (1 oz)          XAU    198270.0700
--------------------------------------------------------------------
  Conversion examples (1 unit of currency -> UAH):

    1 USD  =  44.3583 UAH
    1 EUR  =  51.6375 UAH
    1 GBP  =  59.7462 UAH
--------------------------------------------------------------------
```

---

## Configuration / Налаштування

To change which currencies are displayed, edit the `CURRENCIES` dictionary in `exchange_rates.py`:

```python
CURRENCIES = {
    "USD": "US Dollar",
    "EUR": "Euro",
    "GBP": "British Pound",
    "PLN": "Polish Zloty",
    "CHF": "Swiss Franc",
    "CZK": "Czech Koruna",
    "TRY": "Turkish Lira",
    "XAU": "Gold (1 oz)",
}
```

You can add any currency by its ISO 4217 code using this format:

```python
"CURRENCY_CODE": "Currency Name",
```

For example:

```python
"JPY": "Japanese Yen",
"CNY": "Chinese Yuan",
```

---

## API Reference / Довідка API

This script uses the **[National Bank of Ukraine Exchange Rates API](https://bank.gov.ua/ua/open-data/api-dev)**.

| Endpoint | Description |
|----------|-------------|
| `https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json` | Get all exchange rates / Отримати всі курси валют |

The response is a JSON array with the following fields / Відповідь — масив JSON з наступними полями:

| Field | Description / Опис |
|-------|-------------------|
| `cc` | Currency code (ISO 4217) / Код валюти (ISO 4217) |
| `txt` | Currency name (Ukrainian) / Назва валюти (укр.) |
| `rate` | Exchange rate (how many UAH per unit) / Курс (скільки гривень за одиницю) |
| `exchangedate` | Date of the exchange rate / Дата курсу |
| `enname` | Currency name (English) / Назва валюти (англ.) |

---

## Project Structure / Структура проєкту

```
uah-exchange-rates/
├── exchange_rates.py      # Main script / Головний скрипт
├── run.bat                # Windows batch launcher / Запуск для Windows
├── requirements.txt       # Dependencies note / Нотатка про залежності
└── README.md              # This file / Цей файл
```

---

## License / Ліцензія

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

Цей проєкт ліцензовано згідно з **ліцензією MIT**. Деталі дивіться у файлі [LICENSE](LICENSE).

---

## 📬 Contact / Контакти

**Author / Автор:** [Otec999](https://github.com/Otec999)

---

<p align="center">
  <b>Made with ❤️ for Ukraine 🇺🇦</b>
  <br>
  <i>Зроблено з ❤️ для України 🇺🇦</i>
</p>
