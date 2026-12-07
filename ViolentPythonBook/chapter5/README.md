# Wireless Monitor Mode
```sh
iwconfig wlan0

airmon-ng start wlan0
```

Monitoring interface => `mon0`
Scapy script in wirelessCapture.py

# Bluetooth Attacks
```sh
sudo apt-get install python-bluez bluetooth python-obexftp

hciconfig # Prints out the configuration details for the Bluetooth device
```

# Using Python Regular Expressions to Sniff Credit Cards
Python's `re` library

- ‘.’ Matches any character except a newline 
- ‘[ab]’ Matches either the character a or b 
- ‘[0-9]’ Matches any digits 0-9 
- ‘^’ Matches start of the string 
- ‘*’ Causes the regular expression to match 0 or more repetitions of the previous regular expression 
- ‘+’ Causes the regular expression to match 1 or more repetitions 
- ‘?’ Causes the regular expression to match 0 or 1 repetitions of the preceding regular expression 
- {n} Matches exactly n copies of the previous regular expression

http://www.regularexpressions.info/creditcard.html

```python
import re

def findCreditCard(raw) -> None:
    americaRE = re.findall("3[47][0-9]{13}", raw)
    masterRE = re.findall("5[1-5][0-9]{14}", raw)
    visaRE = re.findall("4[0-9]{12}(?:[0-9]{3})?", raw)
    if americaRE:
        print(f"[+] Found American Express card: {americaRE[0]}")
    if masterRE:
        print(f"[+] Found MasterCard card: {masterRE[0]}")
    if visaRE:
        print(f"[+] Found Visa Card: {visaRE[0]}")

def main() -> None:
    tests: list[str] = []
    tests.append("I would like to buy 1337 copies of that dvd")
    tests.append("Bill my card: 378282246310005 for \$2600")
    for test in tests:
        findCreditCard(test)

if __name__ == "__main__":
    main()
```


