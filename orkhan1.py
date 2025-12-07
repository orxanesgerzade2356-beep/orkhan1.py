qiymet=1.7

def convert_to_usd(amount):
    return round(amount/qiymet, 3)

text=input("AZN daxil et: ")

try:
    azn=float(text)
    usd=convert_to_usd(azn)
    print(f"{azn} AZN={usd} USD")
except:
    print("Düz reqem yazmadin.")