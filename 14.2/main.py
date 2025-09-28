# Get input

areaCode, prefixNum, lineNum = input().split()
areaCode = int(areaCode)
prefixNum = int(prefixNum)
lineNum = int(lineNum)

print('Country  Phone Number')
print('-------  ------------')
print(f'U.S.     +1 ({areaCode}){prefixNum}-{lineNum}')
print(f'Brazil   +55 ({areaCode}){prefixNum + 100}-{lineNum}')
print(f'Croatia  +385 ({areaCode}){prefixNum}-{lineNum + 50}')
print(f'Egypt    +20 ({areaCode + 30}){prefixNum}-{lineNum}')
print(f'France   +33 ({prefixNum}){areaCode}-{lineNum}')

