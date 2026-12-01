

def my_decorator(func):
    def wrapper(*args, **kwargs):
        updated_params = []

        for item in args:
            print("Before params got added security:", item)

            if isinstance(item, dict):
                updated_item = {
                    key: str(value) + "security"
                    for key, value in item.items()
                }
            else:
                updated_item = str(item) + "security"

            updated_params.append(updated_item)

        print("Updated parameters:", updated_params)

        return func(*updated_params, **kwargs)

    return wrapper


@my_decorator
def my_functions(data):
    print("Function executed:", data)


my_functions({'name': 'abhay'})




