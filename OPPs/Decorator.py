def add_security(func):
    def wrapper(params):
        print('(print step - 1) before security: ' + params)
        updata_params = params + ' security'
        print('(print step - 2) connecting to data base with secure params ' + updata_params)
        return func(updata_params)
    return wrapper



@add_security
def my_function(params):
    print(f"(print step - 3) connecting to data base  {params}")

my_function('HKDFR32LKJHFD')



