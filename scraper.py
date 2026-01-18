from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd

def scrape_jobs():
    driver = webdriver.Chrome()
    driver.get("https://www.indeed.com/jobs?q=Full+Stack+Engineer&l=")

    job_cards = WebDriverWait(driver, 20).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.job_seen_beacon"))
    )

    print("Found job cards:", len(job_cards))

    data = []
    for card in job_cards:
        try:
            title = card.find_element(By.CSS_SELECTOR, "h2.jobTitle").text
            company = card.find_element(By.CSS_SELECTOR, "[data-testid='company-name']").text
            link = card.find_element(By.TAG_NAME, "a").get_attribute("href")
            data.append({"Title": title, "Company": company, "Link": link})
        except Exception as e:
            print("Error extracting from card:", e)

    df = pd.DataFrame(data)
    print(df.head())  # Preview before saving

    if not df.empty:
        df.to_csv("jobs.csv", index=False)
        print("Scraping complete! Results saved to jobs.csv")
    else:
        print("No data extracted — check selectors again.")

    driver.quit()

if __name__ == "__main__":
    scrape_jobs()
