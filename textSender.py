import subprocess, time, csv, random

#send function -- from copilot
def send_sms(phone, message):
    try:
        result = subprocess.run(
            ['osascript', 'send_sms.applescript', phone, message],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=20
        )
    except subprocess.TimeoutExpired:
        print(f"Error for {phone}: timeout")
        return False

    output = result.stdout.strip()
    if output.startswith("success"):
        return True
    else:
        print(f"Error for {phone}: {output}")
        return False

#get message
with open('dailyMes.txt', 'r') as f:
    mes = f.read().strip()

#success and failure log
winLog = []
failLog = []

#main loop- STARTS HERE
#get name/number, create message, send_sms(num, message), if success & if fail
with open('cleanList.csv', 'r', newline='', encoding='utf-8') as l:
    reader = csv.reader(l)
    for num , name in reader:
        #retry variables
        sent = False
        i = 0
        #create message
        text = f'Hey {name}, {mes}'

        #send message
        while i < 3:
            sent = send_sms(num , text)

            #sucess
            if sent:
                winLog.append(num)
                time.sleep(random.randint(4,8))
                break

        
            #fail w/retries left
            else:
                i += 1
                time.sleep(5)

        #final fail
        if not sent:
            failLog.append([num, text])

# Save results
with open('success_log.csv', 'w', newline='') as s:
    writer = csv.writer(s)
    for num in winLog:
        writer.writerow([num])

with open('fail_log.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    for e in failLog:
        writer.writerow([e[0],e[1]])