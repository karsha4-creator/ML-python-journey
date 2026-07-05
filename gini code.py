pc=2
fc=2
total=pc+fc
ppass=pc/total
pfail=fc/total
gini=1-(ppass**2+pfail**2)
print("GINI:",gini)


parentgini=0.5
leftgini=0
rightgini=0
weightedgini=(2/4)*leftgini+(2/4)*rightgini
infogain=parentgini-weightedgini
print("INFO GAIN:", infogain)


parentgini=0.5
leftgini=0.5
rightgini=0.5
weightedgini=(2/4)*leftgini+(2/4)*rightgini
infogain=parentgini-weightedgini
print("INFO GAIN:", infogain)