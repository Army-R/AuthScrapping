import requests
from bs4 import BeautifulSoup

session = requests.Session()

# Load the login page
html = session.get('https://authenticationtest.com/simpleFormAuth/').content # Show pure HTML
soup = BeautifulSoup(html, 'html.parser')

# Extract the form action dynamically
form = soup.find('form')
login_url = form['action']

# Login credentials
login_info = {
    'email': 'simpleForm@authenticationtest.com',
    'password': 'pa$$w0rd'
}

# Submit login
response = session.post(login_url, data=login_info)

# Re-fetch after login
html = session.get('https://authenticationtest.com/simpleFormAuth/').content
soup = BeautifulSoup(html, 'html.parser')

# Check navbar text
navbar_text = soup.find(class_='navbar-text').text.strip()
if navbar_text == 'Sign Out':
    print('Login successful')
else:
    print('Login failed: ', navbar_text)