from bs4 import BeautifulSoup as bf
def extract_comment_count(item):
    """
    只检查倒数1、2个span，提取评论数（效率更高）
    """
    span_list = item.find_all("span")
    # 只取倒数2个span（如果span数量不足2个，取现有所有）
    target_spans = span_list[-2:]  # 切片：取最后2个元素，自动适配数量不足的情况

    for span in target_spans:
        span_text = span.get_text(strip=True)
        if "人评价" in span_text:
            comment_count = span_text.replace("人评价", "").strip()
            return comment_count
    # 没找到返回空字符串
    return ""
def parse_movie(html:str)->list:
    soup=bf(html,"html.parser")
    items=soup.find_all("div",class_="item")
    movies=[]
    for item in items:
        title=item.find("span",class_="title").get_text(strip=True)
        rating_num=item.find("span",class_="rating_num").get_text(strip=True)
        comment_count=extract_comment_count(item)
        info = item.find("div", class_="bd").p.get_text()
        year = info.strip().split("\n")[1].strip()[:4]
        movies.append({
            "title":title,
            "rating_num":rating_num,
            "comments":comment_count,
            "year":year
        })
    return movies