import requests
import pandas as pd
import time

TokenAmmount = 100
RequestDelay = 1

url = "https://api.discord.gx.games/v1/direct-fulfillment"
payload = {
    "partnerUserId": "d1f71ced83f25da1623b3e5d64b18b1ac71e35af6eae8095248889cc45603fec"}
headers = {
    "authority": "api.discord.gx.games",
    "accept": "*/*",
    "accept-language": "de-DE,de;q=0.9,en-US;q=0.8,en;q=0.7",
    "content-type": "application/json",
    "origin": "https://www.opera.com",
    "referer": "https://www.opera.com/",
    "sec-ch-ua": "Opera GX;v=105, Chromium;v=119, Not?A_Brand;v=24",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "Windows",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "cross-site",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 OPR/105.0.0.0"
}

responseDF = pd.DataFrame(columns=["responses"])
responseList = []
StartingTime = time.time()
BadStringCounter = 0

for i in range(TokenAmmount):
    # Getting response
    response = requests.request("POST", url, json=payload, headers=headers)
    responseList.append(response.text)

    # Printing code
    print(f"{i*100/TokenAmmount}%")
    TimeUntilNow = time.time() - StartingTime
    SecondsLeftTot = ((TimeUntilNow/(i+1e-10))*TokenAmmount) - TimeUntilNow
    SecondsLeft = SecondsLeftTot % 60
    MinutesLeft = (SecondsLeftTot - SecondsLeft)/60
    HoursLeft = (SecondsLeftTot - MinutesLeft*60) / 60**2
    if HoursLeft > 1:
        print(
            f"{HoursLeft} hours {MinutesLeft} Minutes and {SecondsLeft} seconds left\n")
    if MinutesLeft > 1:
        print(f"{MinutesLeft} Minutes and {SecondsLeft} seconds left\n")
    else:
        print(f"{SecondsLeft} seconds left\n")
    if response.text == '':
        print("Bad string")
        BadStringCounter += 1
    if BadStringCounter >= (TokenAmmount / 10):
        print(
            f"Too many bad string, exiting. Exported {TokenAmmount - BadStringCounter} valid tokens")
        break

    # Waiting to hopefully avoid bad strings
    time.sleep(RequestDelay)


responseDF = pd.DataFrame({'Tokens': responseList})
responseDF.to_csv("NITRO.csv")
print(responseList)
