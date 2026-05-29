import requests
from bs4 import BeautifulSoup
from groq import Groq
import os
import time

# 1. Setup Groq (APNI KEY YAHAN DALO)
client = Groq(api_key="YOUR_GROQ_API_KEY")

def get_site_headlines(url):
    headers = {'User-Agent': 'Mozilla/5.0'}
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        # Hum top ki headlines utha rahe hain
        headings = [h.text.strip() for h in soup.find_all(['h1', 'h2'])[:5]]
        return " | ".join(headings)
    except:
        return ""

def analyze_changes(new_data):
    # AI se analysis karwana
    prompt = f"The following new headlines were found on a competitor's site: {new_data}. Summarize the top 3 most important news for a CEO in 2 professional sentences."
    
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return completion.choices[0].message.content

# --- MAIN LOGIC ---
target_url = "https://techcrunch.com/"
file_path = "last_headlines.txt"

print(f"Checking for updates on: {target_url}...")
current_headlines = get_site_headlines(target_url)

# Check karo agar file pehle se mojud hai
if os.path.exists(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        old_headlines = f.read()
else:
    old_headlines = ""

# Compare karo
if current_headlines != old_headlines:
    print("🚀 NEW UPDATE DETECTED! Sending to AI for Intelligence Report...")
    
    # AI Report lo
    intelligence_report = analyze_changes(current_headlines)
    print("\n--- CEO INTELLIGENCE REPORT ---")
    print(intelligence_report)
    print("-------------------------------\n")
    
    # Nayi headlines save kar lo aglay check ke liye
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(current_headlines)
else:
    print("✅ No new changes detected since last check.")