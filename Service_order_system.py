line="="*100
App_name="Service Order System"
print(line)
print(f"{App_name:>50}")
print(line)
print("Enter your Details:")
Name=input("Enter your name=")
Area=input("Enter your Area=")
Phone=input("Enter your Phone Number=").strip().replace("-","")
Ideal_length=13
while True:
    Phone = input("Enter your phone number: ").strip().replace("-", "")
    if len(Phone) == Ideal_length and Phone.startswith("+92"):
        break
    else:
        print("-----Wrong Phone Number-----")
        print("Enter a 13-digit number starting with +92")
print(line)
Service_hours=5
AC_service=1000
Carpenter_service=1200
Electrician_service=1500
AC_add= 800
Carpenter_add = 800
Electrician_add = 900
print(f"""Select Your service details:
choice1:AC_service={AC_service}
choice2:Carpenter_service={Carpenter_service}
choice3:Electrician_service={Electrician_service}
""")
Service_choice=input("Select Choice (1,2,3):")
print(line)
print(f"Basic Service Hours are {Service_hours}")
Need_AD=(input("Need Additional Service hours=(yes or no)")).strip().lower()
if Need_AD=="yes":
    print(f""" Select additional service hours for Service=
              1-AC_additional_hour_price= {AC_add}
              2-Carpenter_additional_hours_price = {Carpenter_add}
              3-Electrician_additional_hours_price = {Electrician_add}
          """)
    Hours=int(input(f"""Enter  additional hours needed for service="""))
    
    if Service_choice=="1":
        bill=AC_service+(Hours*AC_add)
    elif Service_choice=="2":
        bill=Carpenter_service+(Hours*Carpenter_add)
    elif Service_choice=="3":
        bill=Electrician_service+(Hours*Electrician_add)
else:
    print("No Additional Service hours needed")
    if Service_choice=="1":
        bill=AC_service
    elif Service_choice=="2":
        bill=Carpenter_service
    elif Service_choice=="3":
        bill=Electrician_service
    print(line)

print(f"Thankyou for Order for Service", Name)
print("Our Representative will arrive to", Area)
print("your contact no is", Phone)
print(f"Your total Bill payable is {bill:,}")


