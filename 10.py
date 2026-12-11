f = open("mailbox.txt", "r")
lines = f.readlines()
f.close()

count = 0

for line in lines:
    if "gradebook" in line:
        count += 1

out = open("output.txt", "w")
out.write(str(count))
out.close()
