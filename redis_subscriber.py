import redis

from main import redis_check

redis_client = redis.Redis(host='localhost',port=6379,db=0, decode_responses=True)
pubsub = redis_client.pubsub()
pubsub.subscribe('news')
print(f'Listening to News msgs')
for msg in pubsub.listen():
    if msg['type'] == 'message':
        print(f'Received msg: {msg["data"]}')