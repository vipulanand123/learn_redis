import os, subprocess, redis, time
from redis.commands.json.path import Path

redis_host = 'localhost'
redis_port = 6379
def is_redis_running():
    try:
        client = redis.Redis(host=redis_host, port=redis_port, db=0)
        return client.ping()
    except redis.ConnectionError as e:
        print(f"Connection error: {e}")
        return False

def start_redis():
    print("Starting redis...")
    # os.system("docker run -d --name redis-container -p 6379:6379 redis")
    os.system("docker run -d --name redis-redisjson -p 6379:6379 redislabs/rejson:latest")
    time.sleep(5)

def stop_redis():
    print("Stopping redis...")
    os.system("docker stop redis-redisjson")
    os.system("docker stop redis-container")
    os.system("docker rm redis-redisjson")
    os.system("docker rm redis-container")

# def redis_check():
#     if is_redis_running():
#         print("Redis is already running")
#         redis_client = redis.Redis(host=redis_host, port=redis_port, db=0)  # if decode has to be used in the responses
#         return redis_client
#
#     else:
#         start_redis()
#         if is_redis_running():
#             print("Redis started successfully")
#             redis_client = redis.Redis(host=redis_host, port=redis_port,
#                                        db=0)  # if decode has to be used in the responses
#             return redis_client
#         else:
#             print("Failed to start redis")

if not is_redis_running():
    start_redis()

# redis_client = redis.Redis(host=redis_host, port=redis_port, db=0, decode_responses=True) # No need to use decode in responses
redis_client = redis.Redis(host=redis_host, port=redis_port, db=0) # if decode has to be used in the responses

# Redis String
print(f"{'='*25}Redis string{'='*25}")
redis_client.set('name', 'vipul')
redis_client.set('first_value',0)
print(f'value before increment: {redis_client.get("first_value").decode("utf8")}')
redis_client.incr('first_value')
print(f'value after increment: {redis_client.get("first_value").decode("utf-8")}')
redis_client.delete('name')
print(f'value after deletion: {redis_client.get("name")}')
# stop_redis()()

# Redis List
redis_client = redis_check()
print(f'{"=" * 25}Redis list{"=" * 25}')
redis_client.lpush('list1','a')
redis_client.lpush('list1','b')
redis_client.lpush('list1','c')
list_items = redis_client.lrange('list1',0,-1)
list_items = [each.decode('utf-8') for each in list_items]
print(f"list values are {list_items}")
left_pop = redis_client.lpop('list1').decode('utf-8')
right_pop = redis_client.rpop('list1').decode('utf-8')
print(f'left popped: {left_pop}, right popped: {right_pop}')
final_list = redis_client.lrange('list1',0,-1)
final_list1 = [each.decode('utf-8') for each in final_list]
print(f'final list is: {final_list1}')
# stop_redis()()

# Redis Hashes
redis_client = redis_check()
print(f'{"=" * 25}Redis hashes{"=" * 25}')
redis_client.hset('User1','first_name','Vipul')
redis_client.hset('User1','last_name','Anand')
redis_client.hset('User1','age','34')
first_name = redis_client.hget('User1','first_name').decode('utf-8')
print(f'first name is: {first_name}')
all_val = redis_client.hgetall('User1')
all_val1 = {key.decode('utf-8') for key,value in all_val.items()}
print(f'all values are: {all_val1}')
redis_client.hdel("User1",'age')
print(f'data after deleting age: {redis_client.hgetall("User1")}')
print(f'all values after deleting age: {{key.decode("utf-8") for key,val in redis_client.hgetall("User1").items()}}')
is_first_name_present = redis_client.hexists('User1','first_name')
print(f'Is first name present: {is_first_name_present}')
# stop_redis()()

# Redis Sets
redis_client = redis_check()
print(f"{'='*25}Redis Sets{'='*25}")
redis_client.sadd('Set1','Age')
redis_client.sadd('Set1','FirstName')
redis_client.sadd('Set1','LastName')
redis_client.sadd('Set1','Age')
user_details = redis_client.smembers('Set1')
user_details1 = {each.decode('utf-8') for each in user_details}
print(f'User details: {user_details1}')
is_age_present = redis_client.sismember('Set1','Age')
print(f'Is Age present: {is_age_present}')
redis_client.srem('Set1','Age')
print(f'Updated user details: {[each.decode("utf-8") for each in redis_client.smembers("Set1")]}')
user_details_size = redis_client.scard('Set1')
print(f'Size of Set1: {user_details_size}')
# stop_redis()()

# Redis Sorted Sets
redis_client = redis_check()
print(f"{'='*25} Redis Sorted Sets {'='*25}")
redis_client.zadd('Game Score',{'a':90})
redis_client.zadd('Game Score',{'b':89})
redis_client.zadd('Game Score',{'c':67})
print(f'Leaderboard: {[(player.decode("utf-8"),score) for player,score in redis_client.zrange("Game Score",0,-1, withscores=True)]}')
a_rank = redis_client.zrank('Game Score','a')
print(f"a\'s rank: {a_rank+1}")
redis_client.zrem('Game Score','c')
print(f'Updated leaderboard: {[(player.decode("utf-8"),score) for player,score in redis_client.zrange("Game Score",0,-1,withscores=True)]}')
print(f'Top 2 players: {[(player.decode("utf-8"), score) for player,score in redis_client.zrevrange("Game Score",0,-1,withscores=True)]}')
# stop_redis()()

# Redis Expiry and TTL
redis_client = redis_check()
print(f"{'='*25} Redis Expiry and TTL {'='*25}")
redis_client.set('expiry1','active',ex=10)
redis_client.set('expiry2','active')
for i in range(4):
    if i == 2:
        redis_client.persist('expiry1')
    print(f"Time to live(TTL) for expiry1: is {redis_client.ttl('expiry1')}")
    print(f"Time to live(TTL) for expiry2: is {redis_client.ttl('expiry2')}")
    time.sleep(3)
print(f'value after ttl: {[redis_client.get(each).decode("utf-8") for each in ["expiry1", "expiry2"]]}')
# stop_redis()()

# Redis transaction
redis_client = redis_check()
print(f"{'='*25} Redis Transaction {'='*25}")
def transfer_fund(sender, receiver, amt):
    redis_client.setnx(sender, 300)
    redis_client.setnx(receiver, 40)
    pipeline = redis_client.pipeline()
    pipeline.watch(sender)
    sender_bal = int(redis_client.get(sender))
    if sender_bal > 150:
        pipeline.multi()
        pipeline.decrby(sender, amt)
        pipeline.incrby(receiver,amt)
        pipeline.execute()
        print('Transaction complete')
        print(f"Sender bal: {redis_client.get(sender).decode('utf-8')}, receiver bal: {redis_client.get(receiver).decode('utf-8')}")
    else:
        print('Insufficient funds')
transfer_fund(sender="user1:300", receiver="user2:40", amt=50)
# stop_redis()()

# Redis Scripting(Lua scripts in redis)
redis_client = redis_check()
print(f"{'='*25} Lua Script in Redis {'='*25}")
result1 = redis_client.eval(f'return 1+1',0)
print(f'Simple script 1+1: {result1}')
redis_client.set('sample1','hello')
lua_script = f'return redis.call("GET",KEYS[1])'
value = redis_client.eval(lua_script,1,'sample1')
print(f'Lua script on sample1: {value.decode("utf-8")}')
script_sha = redis_client.script_load(lua_script)
stored_value = redis_client.evalsha(script_sha,1,'sample1')
print(f'Stored Lua script on sample1: {stored_value}')
redis_client.set('sample2','there')
lua_script2 = """
    local result = {}
    for i,key in ipairs(KEYS) do
        table.insert(result, redis.call('GET',key))
    end
    return result
"""
print(f"lua script for multiple keys: {redis_client.eval(lua_script2, 2, 'sample1', 'sample2')}")
# stop_redis()()

# Redis Hyperloglog
redis_client = redis_check()
print(f"{'='*25} Redis Hyperloglog {'='*25}")
redis_client.pfadd('hyperloglog','user1','user2')
count = redis_client.pfcount('hyperloglog')
print(f"initial count: {count}")
redis_client.pfadd('hyperloglog2','user3','user4','user5')
count = redis_client.pfcount('hyperloglog2')
print(f"updated count: {count}")
redis_client.pfmerge('hyperloglog','hyperloglog2')
count = redis_client.pfcount('hyperloglog')
print(f"merged count: {count}")
# stop_redis()()

# Redis Streams
redis_client = redis_check()
print(f"{'='*25} Redis Stream {'='*25}")
redis_client.xadd('stream2',{'user':'vipul','message':'hello'})
redis_client.xadd('stream2',{'user':'anand','message':'there'})
redis_client.xadd('stream2',{'user':'age','message':32})
redis_client.xadd('stream2',{'user':'city','message':'New Delhi'})
message = redis_client.xrange('stream2','-','+')
print(f'\n message in redis stream:')
for msg in message:
    print(f"User:{msg[0]}, data:{msg[1]}")
latest = redis_client.xrevrange('stream2','+','-',count=3)
print(f'\n latest in redis stream:{latest}')
# stop_redis()()

# Redis consumer
redis_client = redis_check()
print(f"{'='*25} Redis Consumer {'='*25}")
try:
    redis_client.xgroup_create('stream3','group1',id='0',mkstream=True)
except redis.exceptions.ResponseError:
    print(f'Consumer group already exists')
redis_client.xadd('stream3',{'user':'vipul','message':'hello'})
redis_client.xadd('stream3',{'user':'anand','message':'there'})
redis_client.xadd('stream3',{'user':'age','message':32})
redis_client.xadd('stream3',{'user':'city','message':'New Delhi'})
messages1 = redis_client.xreadgroup('group1','consumer1',{'stream3':'>'}, count=2)
print(f'Msg read by consumer1')
for stream, msg in messages1:
    for id,data in msg:
        print(f'ID: {id}')
        for user,txt in data.items():
            print(f'User: {user}, Message: {txt}')
# messages2 = redis_client.xreadgroup('group1','consumer2', {'stream3':'>'},count=2)
# print(f'msg read by consumer2')
# for stream,msg in messages2:
#     for id,data in msg:
#         print(f'ID: {id}')
#         for user,txt in data.items():
#             print(f'User: {user}, Message: {txt}')

# Redis Pending Messages
print(f"{'='*25} Redis Pending Messages {'='*25}")
pending_msg = redis_client.xpending_range('stream3','group1','-','+',10)
if not pending_msg:
    print('No pending messages')
else:
    print(f'Pending messages:')
    for each_msg in pending_msg:
        msg_id = each_msg['message_id']
        redis_client.xclaim('stream3','group1','consumer2',5000, [msg_id])
        print(f'Claimed msg ids: {msg_id}')

# Redis Geospatial Indexing
print(f"{'='*25} Redis Geospatial Index {'='*25}")
redis_client.geoadd('places',(77.1025,28.7041,'Delhi'))
redis_client.geoadd('places',(77.5937,12.9716,'Mumbai'))
redis_client.geoadd('places',(77.7811,12.7707,'Bangalore'))
print(f'coordinate for delhi: {redis_client.geopos("places","Delhi")}')
print(f'distance between mumbai and delhi: {redis_client.geodist("places","Delhi","Mumbai")}')
blore_coord = redis_client.geopos('places','Bangalore')[0]
print(f"places within 1500 kms from bangalore: {redis_client.georadius('places',blore_coord[0],blore_coord[1], 1500, unit='km')}")

# Redis Bitmap
print(f"{'='*25} Redis Bitmap {'='*25}")
user = 'user1'
login = [1,0,0,0,1,1]
for day, status in enumerate(login):
    redis_client.setbit(user,day,status)
print("user activity:")
for day in range(7):
    print(f"day {day}: {'logged in' if redis_client.getbit(user,day) else 'Not logged in'}")
print(f'total active days: {redis_client.bitcount(user)}')

# Redis JSON
print(f"{'='*25} Redis JSON {'='*25}")
user_data = {
    "name": "Alice",
    "age": 30,
    "email": "alice@example.com",
    "preferences": {
        "language": "English",
        "theme": "dark"
    },
    "tags": ["developer", "python", "redis"]
}
redis_client.json().set('user_jsn',Path.root_path(),user_data)
print(f"Json data stored")
json_data = redis_client.json().get('user_jsn')
print(f"retrived json data: {json_data}")
redis_client.json().set('user_jsn',Path('.age'),65)
print(f"Updated data = {redis_client.json().get('user_jsn',Path('.age'))}")
redis_client.json().delete('user_jsn',Path('.name'))
print(f"data after deletion = {redis_client.json().get('user_jsn')}")
redis_client.json().arrappend('user_jsn',Path('.tags'),'Append1')
print(f'data after update: {redis_client.json().get("user_jsn",Path(".tags"))}')

# stop_redis()()
p=0