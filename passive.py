#!/usr/bin/env python3
import argparse
import requests
import os

# I think this function finds the next file name to save results
def get_next_result_filename():
    base = "result.txt"
    counter = 1
    # loop to find a file name that doesn't exist yet
    while os.path.exists(f"result{counter}.txt" if counter > 1 else base):
        counter += 1
    if counter > 1:
        return f"result{counter}.txt"
    else:
        return base

# This function tries to split the full name into first and last name
def search_full_name(full_name):
    parts = full_name.split()
    if len(parts) < 2:
        return "Error: Please provide both first and last name."
    first = parts[0]  # I think this is the first name
    last = ' '.join(parts[1:])  # and this is the last name

    # I am just putting some mock data here for address and number
    result = f"First name: {first}\nLast name: {last}\nAddress: [Mock] 123 Main St, Anytown\nNumber: [Mock] +1234567890\n"
    return result

# This function gets info about the IP address
def search_ip(ip):
    try:
        response = requests.get(f"http://ipinfo.io/{ip}/json")
        data = response.json()
        isp = data.get('org', 'Unknown')  # I think this is the ISP
        city = data.get('city', 'Unknown')  # and this is the city
        result = f"ISP: {isp}\nCity: {city}\n"
        return result
    except Exception as e:
        return f"Error fetching IP info: {str(e)}\n"

# This function checks if the username exists on some social networks
def search_username(username):
    username = username.lstrip('@')  # remove @ if user put it

    networks = [
        ('Facebook', f"https://www.facebook.com/{username}"),
        ('Twitter', f"https://twitter.com/{username}"),
        ('LinkedIn', f"https://www.linkedin.com/in/{username}"),
        ('Instagram', f"https://www.instagram.com/{username}"),
        ('Skype', f"https://join.skype.com/invite/{username}")  # I think Skype uses a different URL
    ]

    results = []
    for name, url in networks:
        try:
            response = requests.head(url, timeout=5)
            if response.status_code == 200:
                results.append(f"{name}: yes")
            else:
                results.append(f"{name}: no")
        except:
            results.append(f"{name}: no")

    return '\n'.join(results) + '\n'

def main():
    parser = argparse.ArgumentParser(description='Passive Recon Tool v1.0.0')  # I think this sets up the command line args
    parser.add_argument('-fn', '--fullname', help='Search with full name')
    parser.add_argument('-ip', help='Search with IP address')
    parser.add_argument('-u', '--username', help='Search with username')

    args = parser.parse_args()

    if args.fullname:
        result = search_full_name(args.fullname)
    elif args.ip:
        result = search_ip(args.ip)
    elif args.username:
        result = search_username(args.username)
    else:
        parser.print_help()
        return

    filename = get_next_result_filename()  # get the file name to save results
    with open(filename, 'w') as f:
        f.write(result)
    print(f"Saved in {filename}")

if __name__ == '__main__':
    main()
