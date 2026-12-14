file = open("mailbox.txt", "r")

logs = []

for line in file:
    if line.startswith("Log:"):
        log = next(file).strip()
        logs.append(log)

file.close()

file = open("output.txt", "w")

for item in logs:
    file.write(item + "\n")

file.close()