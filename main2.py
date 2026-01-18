#a program to check whether a tuple is a palindrome or not
def palindrome(a): 
    #find the lenght of the tuple   
    length = len(a)-1#reverse the tuple
    #count of values in the tuple
    s=0
    while(s<=length):
        if(a[s]!=a[length-s]):
            #not a paliindrome
            return False
        s=s+1
        length=length-1
    return True 
a=(1,2,2,2,1)
if (palindrome(a)):
    print("The tuple is a palindrome")
else:
    print("The tuple is not a palindrome")
