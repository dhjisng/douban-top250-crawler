import random
from crawler import fetch_top250_page
from parser import parse_movie
from storage import save_to_csv
import time
def main():
    all_movies=[]
    for start in range(0,250,25):
        print(f"正在爬取start={start}")
        try:
            html=fetch_top250_page(start)
        except Exception as e:
            print(f"请求失败:",e)
            print(f"跳过本页")
            continue
        movies=parse_movie(html)
        all_movies.extend(movies)
        time.sleep(random.uniform(3,8))
    print(f"总共获取{len(all_movies)}条电影信息")
    save_to_csv(all_movies)
if __name__ =="__main__":
    main()
#