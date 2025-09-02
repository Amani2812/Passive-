OSINT and Investigative Methods (Simplified)
What is OSINT?

OSINT means Open Source Intelligence. It’s the practice of collecting and analyzing information from publicly available sources like websites, social media, public records, and free APIs.

Unlike active reconnaissance (where you directly interact with a target, e.g., scanning ports), OSINT is passive—you just gather data that’s already out there without alerting the target.

Key points about OSINT:

Uses public sources (websites, forums, social media, public databases).

Legal and ethical if used responsibly (e.g., with permission in security testing).

Non-intrusive: No direct probing of the target.

Broad: Data from many sources can be combined for insights.

OSINT is used in cybersecurity, journalism, law enforcement, and threat intelligence.

Investigative Methods in This Project

This project is a passive reconnaissance tool written in Python. It shows how OSINT techniques can collect information on three inputs: a full name, an IP address, or a username. The results are saved into text files (result.txt, result2.txt, etc.).

1. Full Name Search (-fn)

How it works: Splits a full name into first and last name.

OSINT idea: Could check public directories or APIs for phone numbers/addresses.

Demo data: The code uses mock (fake) information for practice.

Passive because: It uses public records without contacting the person.

2. IP Address Search (-ip)

How it works: Uses the free API http://ipinfo.io/{ip}/json to get details about the IP.

OSINT idea: Finds info like ISP and location from public IP databases.

Passive because: Queries a third-party API, not the target directly.

Note: Includes error handling for network issues.

3. Username Search (-u)

How it works: Removes “@” if present, then checks if the username exists on sites like Facebook, Twitter, LinkedIn, Instagram, and Skype by sending simple requests.

OSINT idea: If a profile exists, the username is in use.

Passive because: It only checks public profiles, no login or scraping.

Limitations: May miss private accounts or face rate limits.

Other Details

Language: Python 3 with argparse, requests, and os.

Output: Prints results to console and saves them to text files.

Ethics: For educational use only. Real investigations require permission to avoid legal trouble.