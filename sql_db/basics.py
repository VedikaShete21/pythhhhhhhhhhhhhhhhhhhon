import json
'''food_ratings = {"organic dog food" : 2, "human food" : 10, "organic cat food": 4.0, "organic bird food": 5}
json_string = json.dumps(food_ratings)
print(json_string)'''

person ={
    "name": "John",
    "isTall": True,
    "age": 30,
    "hobbies": ["reading", "traveling", "swimming"],
    "work":{
        "work" : None,
        "home" : ["India", "Delhi"]
    },

    "friends": [
        {
            "name": "Alice",
            "hobbies": ["painting", "cycling"]
        },
        {
            "name": "Bob",
            "hobbies": ["gaming", "hiking"]
        }
    ]
}
with open("person.json", mode="w",encoding="utf-8") as write_file:
    json.dump(person, write_file)

