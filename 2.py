file = open("mailbox.txt", "r")

domains = set()

for line in file:
    if line.startswith("From: "):
        email = line.split()[1]
        domain = email.split("@")[1]
        domains.add(domain)

file.close()

file = open("output.txt", "w")

for d in sorted(domains):
    file.write(d + "\n")

file.close()

