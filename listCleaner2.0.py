import csv
import re


#strip nondigits
def digOnly(num):
    dNum = str(num)
    dNum = re.sub(r"\D", "", dNum)
    return dNum
         
# strip leading 1's
def standNum(num):
    if len(num)== 11 and num[0] == '1':
        return num[1:]
    else:
        return num
             
#check for fakes
#indicators checked: name only 1 char, number wrong length, number 1 or two digit types
def checkFakes(na , nu):
    if len(na) <= 1:
        return False
    if len(nu) != 10:
        return False
    if len(set(nu)) <= 2:
         return False
    if nu == '1234567890':
         return False
    else:
         return True

#put numbers in e. 164 format
def e164(nu):
     return '+1' + nu

#dictionary to store entries
ent = {}

#raw list
with open ("rawList.csv", 'r') as raw:
    reader =csv.reader(raw)
#begin for loop
    for line in reader:
            number , name = line[0] , line[1]
            dNum = digOnly(number)
            dNum = standNum(dNum)
            validity = checkFakes(name , dNum)
            if validity == True:
                ent[e164(dNum)] = name

#create clean list
with open('cleanList.csv' , 'w') as f:
     writer = csv.writer(f)
     for i in ent:
          writer.writerow([i, ent[i]])