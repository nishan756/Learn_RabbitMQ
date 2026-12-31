from connection import channel

# Deleting an exchange

channel.exchange_delete(

    exchange = "logs",

    if_unused = True 
)

# Creating an exchange

channel.exchange_declare(

    exchange = "logs",

    exchange_type = "fanout",

    durable = True,

)

# Bind and exchange

'''
Echange To Exchange Binding মানে হলো একটা এক্সচেঞ্জ এর সাথে অন্য এক্সচেঞ্জ এর ম্মধ্যকার কানেকশন। অর্থাৎ, একটি এক্সচেঞ্জ এর কাছে মেসেজ আসলে তা চাইলে অন্য এক্সচেঞ্জ এর মধ্যে ফরওয়ার্ড করতে পারে। 

Source Exchange : যে এক্সচেঞ্জ থেকে মেসেজ আসবে। 
Destination Exchange : যে এক্সচেঞ্জ মেসেজ রিসিভ করবে। 

'''

exchange = channel.exchange_declare("logs2", exchange_type = "fanout")

channel.exchange_bind(

    destination = "logs2",

    source = "logs",

    routing_key = "log_queue"
)

channel.exchange_unbind(

    destination = "logs2",

    source = "logs",

    routing_key = "log_queue"
)