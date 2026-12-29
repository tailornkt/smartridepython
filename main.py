from util.ride import calculate_fare,get_traffic_multiplier

print("smart ride advisor")

distance = float(input("enter ride distance :"))
trafic = input("enter trafic type low/medium/high :10").lower()

baseprice = 100
perKm = 10

if trafic == "low":
    baseprice = 100
    perKm = 12
elif trafic == "medium":
    baseprice = 200
    perKm = 15
else:
    baseprice = 300
    perKm = 15

print("total fare of ride is ", calculate_fare(distance=distance,base_price=baseprice,per_km=perKm)* get_traffic_multiplier(traffic=trafic))

