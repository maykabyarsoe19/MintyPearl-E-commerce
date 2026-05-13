from intasend import APIService
from redis.commands.helpers import nativestr

API_PUBLISHABLE_KEY = 'ISPubKey_test_358ccdf4-f5c2-4527-95de-bd61214fd400'
API_TOKEN = 'ISSecretKey_test_e8882fd6-e74d-48fe-affe-a3d7fc62c922'

service = APIService(token=API_TOKEN,publishable_key = API_PUBLISHABLE_KEY,test=True)

create_order = service.collect.mpesa_stk_push(phone_number=254708374149,email='isabella1926@gmail.com', amount=100,
                                              narrative='Purchase of items')

print(create_order)
