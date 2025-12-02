import asyncio
from requests_html import AsyncHTMLSession
import csv

query = input("Enter the date (YYYY-MM-DD): ")
safe_query = query.replace("/", "-")

asession = AsyncHTMLSession()

async def fetch():
    url = f"https://www.yallakora.com/match-center?date={query}"
    r = await asession.get(url)
    await r.html.arender(timeout=20)  # هنا بدل render نستخدم arender
    match_list = []

    filters = r.html.find("div.matchCard")
    for match_filter in filters:
        filter_title = match_filter.find("h2", first=True).text if match_filter.find("h2") else "No Title"
        all_matches = match_filter.find("li")
        for match in all_matches:
            team1 = match.find(".team1", first=True).text if match.find(".team1") else "N/A"
            team2 = match.find(".team2", first=True).text if match.find(".team2") else "N/A"

            m_result = match.find(".MResult", first=True)
            if m_result:
                scores = m_result.find(".score")
                score = f"{scores[0].text} - {scores[1].text}" if len(scores) >= 2 else "N/A"
                time_match = m_result.find(".time", first=True).text if m_result.find(".time") else "N/A"
            else:
                score = "N/A"
                time_match = "N/A"

            match_list.append({
                "Title": filter_title,
                "Team1": team1,
                "Team2": team2,
                "Score": score,
                "Time": time_match
            })

    # حفظ CSV
    keys = ["Title", "Team1", "Team2", "Score", "Time"]
    with open(f"matches_{safe_query}.csv", "w", newline="", encoding="utf-8") as f:
        dict_writer = csv.DictWriter(f, keys)
        dict_writer.writeheader()
        dict_writer.writerows(match_list)

    print("File created successfully")

# تشغيل الـ async function
asyncio.run(fetch())
