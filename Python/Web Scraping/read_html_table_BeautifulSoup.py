# Using urllib.request

import urllib.request
import lxml
from bs4 import BeautifulSoup
import pandas as pd
from io import StringIO

url = "https://www.w3schools.com/html/html_tables.asp"
headers = [('User-Agent', 'Mozilla/5.0')]

opener = urllib.request.build_opener()                   # build opener
opener.addheaders = headers                   # add header
urllib.request.install_opener(opener)                   # install opener

httpresponse = urllib.request.urlopen(url)                   # get http.client.HTTPResponse from url

bs = BeautifulSoup(httpresponse.read(), 'html.parser')       # read HTTPResponse and parse it with BeautifulSoup. Parser eptions: html.parser, lxml, html5lib
find_element = bs.find(attrs={'id': 'customers'})                    # find table element using id tag

tables = pd.read_html(StringIO(str(find_element)))       # extract list of tables using pandas 
table = tables[0]                       # tables is a list. Extract DataFrame from list of DataFrames


# Using requests:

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

formatted_page = BeautifulSoup(page, 'lxml')       # format page in a human readable form. Parser eptions: html.parser, lxml, html5lib

# Alternatively: formatted_page = BeautifulSoup(response.text, 'lxml')

tables = pd.read_html(StringIO(page), attrs = {'id': 'customers'})       # read table from html using pandas. Select table using id
table = tables[0]						# tables is a list. Extract DataFrame from list of DataFrames
