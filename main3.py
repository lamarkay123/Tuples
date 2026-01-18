#a program to predict weather based on a given tuple
weather=(1,0,1,1,0,0,1)#0 for sunny and 1 for rainy
#initilaize the variables
sunny=0
rainy=0
for i in range(0,7):
    if(weather[i]==0):
        sunny=sunny+1
    else:
        rainy=rainy+1
if(sunny>rainy):
    print("The week will be sunny")
else:
    print("The week will be rainy")        
