import requests
from kavenegar import *


response = requests.get("https://icanhazdadjoke.com/slack")
data = response.json()
joke = data['attachments'][0]['text']


api = KavenegarAPI("4930423832517A636E7939483661676C646D33444B4677674D57546657695035556E6154366B6B374F44453D")
params = {
    'sender': '2000660110',     
    'receptor': '09011220337', 
    'message': joke
}
api.sms_send(params)

print("Payam ba movafaqiyat ersal shod!")
