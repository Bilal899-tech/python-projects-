import asyncio
import json
import re
import sys
from playwright.async_api import async_playwright

# Fix for Windows NotImplementedError
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

async def scrape_leads(url):
    print(f"Scouting leads from: {url}")
    
    async with async_playwright() as p:
        # Launch browser
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        try:
            # Go to the target URL
            await page.goto(url, wait_until="networkidle")
            
            # Extract basic info
            # This is a generic approach. In a real scenario, we'd use specific selectors.
            content = await page.content()
            
            # Simple regex for emails
            emails = list(set(re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', content)))
            
            # Try to find business names and descriptions
            # We'll look for headings and nearby paragraphs
            leads = []
            
            # For demonstration, let's look for common patterns in directories
            # (e.g., card-like structures)
            business_elements = await page.query_selector_all('div.business-card, div.listing, section.business')
            
            if not business_elements:
                # Fallback: just get the title and some description
                title = await page.title()
                description = await page.locator('meta[name="description"]').get_attribute('content') or ""
                
                leads.append({
                    "name": title,
                    "email": emails[0] if emails else "N/A",
                    "description": description,
                    "url": url
                })
            else:
                for el in business_elements:
                    name = await el.inner_text() # This would need more refinement
                    leads.append({
                        "name": name.split('\n')[0],
                        "email": "N/A", # Harder to associate without specific selectors
                        "description": name,
                        "url": url
                    })
            
            # Save to leads_raw.json
            with open('leads_raw.json', 'w') as f:
                json.dump(leads, f, indent=4)
            
            print(f"Found {len(leads)} potential leads. Saved to leads_raw.json")
            return leads

        except Exception as e:
            print(f"Error scouting {url}: {e}")
            return []
        finally:
            await browser.close()

if __name__ == "__main__":
    # Example target (a business directory or similar)
    target_url = "https://www.yellowpages.com.pk/categories/software-companies" # Example
    asyncio.run(scrape_leads(target_url))
