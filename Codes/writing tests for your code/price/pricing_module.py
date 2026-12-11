def calculate_price(km, minute, surge=1.0):
    # base_price = 5 + km * 1.5 + minute * 0.3
    # if base_price <= 8:
    #     base_price = 8
    #
    # return base_price * surge
    return round(max(5 + km * 1.5 + minute * 0.3, 8) * surge, 1)