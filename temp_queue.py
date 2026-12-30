from connection import channel

# Queue declare করার সময় নাম না দিলে সার্ভার নিজে থেকে র‍্যান্ডম নাম এসাইন করে। 
# 
# কানেকশন ক্লোজ করলে কিউ ডিলেট হয়ে যায়

queue = channel.queue_declare(

    queue = "",

    exclusive = True

)

# Result : amq.gen-vPfOItOfSJyoZVUkIEG2Wg (Random)

print(queue.method.queue)


queue = channel.queue_declare(

    queue = "temp_queue",

    exclusive = True
)

# Result : temp_queue

print(queue.method.queue)