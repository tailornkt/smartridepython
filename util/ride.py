
def calculate_fare(distance,base_price,per_km):
    fare =  base_price + distance * per_km
    return fare


def get_traffic_multiplier(traffic):
    multiplier = 1
    if traffic == "low":
        multiplier = 1.0
    elif traffic == "medium":
        multiplier = 1.2
    else:
        multiplier = 1.5

    return multiplier




