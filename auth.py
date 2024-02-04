# .gitignore should include reference to config.py
import pynetbox
import urllib3
urllib3.disable_warnings()

nb_api_key = "REMOVED"
nb_username = "netbox"
nb_password = "REMOVED"
nb_url = "https://netbox.int.flexcloud.com.br/"

NETBOX_URL = nb_url
NETBOX_TOKEN = nb_api_key

nb = pynetbox.api(url=NETBOX_URL, token=NETBOX_TOKEN)
nb.http_session.verify = False