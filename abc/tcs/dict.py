users = [
    {"name": "A", "age": 20},
    {"name": "B", "age": 25},
    {"name": "C", "age": 20}
]

def fn_group_by_age(users):
    result = {}

    for user in users:
        age = user["age"]
        name = user["name"]

        if age not in result:
            result[age] = []

        result[age].append(name)

    print(result)

fn_group_by_age(users)