import  re
'''



'''

# number="+91867635499"
#
# pattern=r"^\+?[1-9]\d{1,3}[-\s]?\d{6,12}$"
# print(re.search(pattern,number))


pattern=r"^(?=.*\d)(?=.*[A-Z])(?=.*[@$!%*?&#])[A-Za-z0-9@$!%*?#&]{8,12}$"
s="Eb3I1#23*33"

print(re.search(pattern,s))