from lxml import html
import requests

url = 'https://app.milanote.com/1REeNn1sB5cier/data-science-or-analystcloud-engineer'
response = requests.get(url)
tree = html.fromstring(response.content)

# Extract all link texts
link_titles = tree.xpath('//a/text()')

for title in link_titles:
    print(title)