print("=== Welcome to Ride Builder!===")
VehicleChoice = int(input("Type 1 for Bike and 2 for Car"))
if VehicleChoice == 1:
    Biketype = int(input("Type 1 for mountain bike and 2 for sports bike"))
    if Biketype == 1:
        print("You are using a mountain bike. This can be used in rough terrain to pass through small gaps and have maximum range and stability for the size. Would reccomend to an avid mountineer/traveller of rough terrain. Would not reccomend for normal usage or sports usage.")
    else:
        print("You are using a sports bike. This is a symbol of wealth, power and a passion for motorsport. It can be kept on display or ridden. It can travel incredible speeds for its size, and even compared to drag cars. However, it requires smooth roads, so would not reccomend for normal use or rough terrain.")
elif VehicleChoice == 2:
    Cartype = int(input("Type 1 for Sedan, and 2 for SUV"))
    if Cartype == 1:
        print("You are using a sedan. This car is smooth and low to the ground, and it is fast on highways. It saves fuel and has a big trunk for bags. Would recommend for city driving and long trips on smooth roads. Would not recommend for rough terrain or carrying lots of big things.")
    else:
        print("You are using an SUV. This car is tall and roomy, with space for people and bags. It sits high off the ground, so it can handle bumpy roads and mud. Would recommend for families and rough terrain. Would not recommend for racing, since it is heavier and uses more gas.")
else:
    print(" - == !INVALID-CHOICE! == - ")
print("=== Your custom ride is ready! ===")