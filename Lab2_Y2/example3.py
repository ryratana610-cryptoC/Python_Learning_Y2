saving = 50
interest_rate = (5.6/100)
for year in range(1,31):
    saving += saving * interest_rate
    print(f"Total :{saving:.2f}")
    