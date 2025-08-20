import requests 
from bs4 import BeautifulSoup 

response = requests.get('https://www.geeksforgeeks.org/python/python-programming-language-tutorial/')

soup = BeautifulSoup(response.content, 'html.parser')
content = soup.find_all('p')



content_div = soup.find('div', class_='article--viewer_content')
if content_div:
    for para in content_div.find_all('p'):
        print(para.text.strip())
else: 
    print("NO article content found.")


#print(content)
#print(soup.prettify())