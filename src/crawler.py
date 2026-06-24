from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import pandas as pd
import time


def get_driver():
    """Chrome 드라이버 설정"""
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
    return webdriver.Chrome(options=options)


def get_article_links(driver, category_id="105", pages=1, max_links=50):
    """카테고리 페이지에서 기사 링크 수집"""
    links = []
    for page in range(1, pages + 1):
        url = (
            f"https://news.naver.com/main/main.naver"
            f"?mode=LSD&mid=shm&sid1={category_id}&page={page}"
        )
        driver.get(url)
        time.sleep(2)

        soup = BeautifulSoup(driver.page_source, "html.parser")
        for a in soup.find_all("a", href=True):
            href = a["href"]
            if "/article/" in href and href not in links:
                if href.startswith("http"):
                    links.append(href)
                else:
                    links.append("https://news.naver.com" + href)

            if len(links) >= max_links:
                return links

        print(f"  페이지 {page} 완료 (누적 {len(links)}개)")

    return links


def get_article_content(driver, url):
    """기사 본문 크롤링"""
    try:
        driver.get(url)
        time.sleep(1.5)

        soup = BeautifulSoup(driver.page_source, "html.parser")

        # 제목
        title_tag = (
            soup.select_one("#title_area span") or
            soup.select_one(".media_end_head_headline")
        )
        title = title_tag.get_text(strip=True) if title_tag else ""

        # 본문
        content_tag = (
            soup.select_one("#dic_area") or
            soup.select_one(".go_trans._article_content")
        )
        content = content_tag.get_text(strip=True) if content_tag else ""

        # 날짜
        date_tag = soup.select_one(".media_end_head_info_datestamp_time")
        date = date_tag.get("data-date-time", "") if date_tag else ""

        return {"title": title, "content": content, "date": date, "url": url}

    except Exception as e:
        print(f"  [오류] {url} - {e}")
        return None


def crawl_naver_news(max_links=50):
    """전체 크롤링 실행"""
    driver = get_driver()
    articles = []

    try:
        print("[IT/과학] 링크 수집 중...")
        links = get_article_links(driver, category_id="105", pages=1, max_links=max_links)
        print(f"총 {len(links)}개 링크 수집 완료\n")

        for i, link in enumerate(links):
            article = get_article_content(driver, link)
            if article:
                articles.append(article)
            print(f"[{i+1}/{len(links)}] {article['title'][:30] if article else '실패'}...")

    finally:
        driver.quit()

    df = pd.DataFrame(articles)
    df = df[df["content"].str.len() > 50].reset_index(drop=True)

    print(f"\n✅ 총 {len(df)}개 기사 수집 완료")
    return df


if __name__ == "__main__":
    df = crawl_naver_news(max_links=50)
    with open("../data/naver_news.csv", "w", encoding="utf-8-sig") as f:
        for content in df["content"]:
            f.write(content + "\n")
    print("📁 naver_news.csv 저장 완료")