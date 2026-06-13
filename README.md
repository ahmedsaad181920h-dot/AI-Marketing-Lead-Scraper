# 🎯 AI Marketing Lead Scraper

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Status-Active-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Focus-Lead%20Gen-orange?style=for-the-badge" />
</p>

## 🚀 Overview
A lightweight, intelligent Python tool designed for marketing engineers to automatically scan websites, detect marketing technologies (like Google Analytics and Facebook Pixels), and score the "marketing maturity" of potential leads.

## ✨ Key Features
- **Tech Detection:** Automatically identifies Google Analytics, Facebook Pixels, and other tracking tags.
- **Maturity Scoring:** Calculates a marketing score based on the presence of tracking and optimization tools.
- **Data Export:** Saves analyzed leads directly into CSV/JSON for CRM integration.
- **Smart Headers:** Mimics real browser behavior to avoid bot detection.

## 🛠 Tech Stack
- **Language:** Python
- **Libraries:** BeautifulSoup4, Requests, Pandas
- **Automation:** Can be scheduled via Cron or GitHub Actions.

## 📦 Quick Start
1. **Clone the repo:**
   ```bash
   git clone https://github.com/ahmedsaad181920h-dot/AI-Marketing-Lead-Scraper.git
   ```
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the scraper:**
   ```bash
   python src/scraper.py
   ```

## 📊 Sample Output
| Business Name | Google Analytics | FB Pixel | Marketing Score |
| :--- | :---: | :---: | :---: |
| Example Corp | ✅ | ❌ | 50/100 |
| Tech Solutions | ✅ | ✅ | 100/100 |

---
**Developed by Ahmed Saad**
*Marketing Engineer & Automation Specialist*
