import requests 
 
response = requests.get('https://www.geeksforgeeks.org/python-web-scraping-tutorial/')


print(response.status_code)
print(response.content)