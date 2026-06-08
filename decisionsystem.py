import sys
import requests
from wetherapi import main1

score = 100

def decisionsys():
    while True:
        task1 = main1()
        temperature , windspeed = task1
        decisionlogic(temperature, windspeed)
        continue_decision = input("do you want to check another event? (yes/no) ")
        if continue_decision.lower() != "yes":
            print("thank you for using our service")
            break
    
    
    
def decisionlogic(temperature, windspeed):
    event = input("enter your event \n 1.football 2.cricket 3.concert 4.camping 5.cycling \n")
    if event == "1" or event == "football":
        if temperature > 30 or windspeed > 20:
            print("not suitable for football beacause temperature is above 30C or windspeed is above 20kmph")
            get_rating(score - 50)
            
        else:
            print("suitable for football as temperature is below 30C and windspeed is below 20kmph")
            get_rating(score - 10)
    elif event == "2" or event == "cricket":
        if temperature > 35 or windspeed > 25:
            print("not suitable for cricket beacause temperature is above 35C or windspeed is above 25kmph")
            get_rating(score - 45)
        else:
            print("suitable for cricket as temperature is below 35C and windspeed is below 25kmph")
            get_rating(score - 10)
    elif event == "3" or event == "concert":
        if temperature > 28 or windspeed > 15:
            print("not suitable for concert beacause temperature is above 28C or windspeed is above 15kmph")
            get_rating(score - 40)
        else:
            print("suitable for concert as temperature is below 28C and windspeed is below 15kmph")
            get_rating(score - 10)
    elif event == "4" or event == "camping":
        if temperature > 25 or windspeed > 10:
            print("not suitable for camping beacause temperature is above 25C or windspeed is above 10kmph")
            get_rating(score - 35)
        else:
            print("suitable for camping as temperature is below 25C and windspeed is below 10kmph")
            get_rating(score - 10)
    elif event == "5" or event == "cycling":
        if temperature > 32 or windspeed > 18:
            print("not suitable for cycling beacause temperature is above 32C or windspeed is above 18kmph")
            get_rating(score - 30)
        else:
            print("suitable for cycling as temperature is below 32C and windspeed is below 18kmph")
            get_rating(score - 10)
    else:
        print("invalid event choice")
    print("thank you for using our service")
            
            
def get_rating(score):
    if score >= 80:
        print ("🟢 Excellent conditions")
    elif score >= 60:
        print("🟡 Acceptable conditions")
    elif score >= 40:
        print("🟠 Risky conditions")
    else:
        print("🔴 Not suitable")
            
if __name__ == "__main__":
    decisionsys()
        
