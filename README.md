# Iden Challenge Automation Script

A Python-based Playwright automation script for the Iden data extraction challenge. Designed to navigate a protected web UI, log in, traverse through the challenge workflow, extract product data, handle pagination, and output a structured JSON.

---

##  Project Overview

This script automates the following flow:

1. **Login** to the Iden Challenge using email & password  
2. **Navigate** through the challenge flow:
   - Launch Challenge  
   - Start Journey  
   - Continue Search  
   - Select Inventory Section  
3. **Load and Scrape** product cards displayed in `.shadow-sm` containers  
4. **Paginate** over multiple pages using the "Next" button  
5. **Extract** product details such as ID, name, price, manufacturer, description, size, SKU, and last updated  
6. **Save** results into `products.json`

---

##  Repository Structure
├── main.py 
├── products.json 
├── README.md


---

##  How to Run

1. **Clone the repository:**

   ```bash
   git clone https://github.com/Mahesh-M18/iden_challenge.git
   cd iden_challenge
   ```
2. **Install dependencies:**
   ```bash
   pip install playwright
   playwright install
   ```
3. **Run the scraper:**
   ```bash
   python main.py
   ``` 


## Output Format

**products.json is a JSON array where each entry looks like:**
  ~~~bash
   {
     "id": "0",
     "name": "Deluxe Home & Kitchen Lite",
     "price": "$774.44",
     "manufacturer": "MegaManufacturing",
     "last_updated": "2025-08-29",
     "description": "A powerful, affordable home & kitchen product...",
     "size": "28×11×21 cm",
     "sku": "HOM-3924-0"
   }
  ~~~
