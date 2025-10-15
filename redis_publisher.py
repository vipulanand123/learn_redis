import redis
import time
from main import redis_check

redis_check()
redis_client = redis.Redis(host='localhost',port=6379,db=0, decode_responses=True)
channel1 = 'news'
for i in range(5):
    msg = f'Breaking News: {i+1}'
    redis_client.publish(channel1,msg)
    print(f'Msg published: {msg}')
    time.sleep(2)
