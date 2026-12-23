monthly_saving =50
monthly_interest =(3/100)/12
total_saving=0
for month in range(1,13):
    total_saving += (total_saving* monthly_interest) + monthly_saving
principal = monthly_saving * 12 
total_interest = total_saving - principal

print(f"Total :{total_saving:.2f}")
print(f"Principal :{principal},Total interest :{total_interest:.2f}$") 

    