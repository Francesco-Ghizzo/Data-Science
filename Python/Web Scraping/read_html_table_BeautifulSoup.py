import requests
import lxml
from bs4 import BeautifulSoup
import pandas as pd
from io import StringIO

url = "https://www.w3schools.com/html/html_tables.asp"	
headers = {'User-Agent': 'Mozilla/5.0'}

response = requests.get(url, headers=headers)					# get page from a given url

encoding = response.encoding
page = response.content.decode(encoding)			# decode page content in non human readable form 

formatted_page = BeautifulSoup(response.text, 'lxml')		# format page in a human readable form

tables = pd.read_html(StringIO(page), attrs = {'id': 'customers'})		# read table from html using pandas. Select table using id
table = tables[0]						# tables is a list. Extract DataFrame from list of DataFrames
