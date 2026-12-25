def build_profile(first,last,**user_info):
    profile = {}
    profile['first_name'] = first
    profile['last_name'] = last
    for key,value in user_info.items():
        profile[key] = value
    return profile

user_profile = build_profile('albert','einstein',location='princeton',field='physics')
print(user_profile)
user_profile = build_profile('john','doe',location='new york',field='math')
print(user_profile)
user_profile = build_profile('jane','doe',location='boston',field='chemistry')
print(user_profile)