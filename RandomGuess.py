import random
import time

def RandomGuessGame():
    randomnumber=random.randint(1,10)
    userinput=0
    userattempt=0
    print("Guess The Number Betwwen 1 To 10")

    while(randomnumber!=userinput):
        userinput=int(input("Guess the number : "))

        if(userinput<=randomnumber):
            print(f"---Guess The Higther Number than {userinput}--")
        else:
            print(f"---Guess The Smaller Number than {userinput}---")
        userattempt+=1

    print(f"You takes {userattempt} attempt to guess number {randomnumber}\n")
    computerattempt=0
    computernumber=0

    print("-----Computer is playing------\n\n")
    time.sleep(1)

    cnt=0
    while(randomnumber!=computernumber):

        if(cnt==0):
            computernumber=random.randint(1,10)
            cnt+=1

        if(computernumber<=randomnumber):
            print(f"---Guess The Higther Number than {computernumber}---")
            computernumber=random.randint(computernumber,10)
        else:
            print(f"---Guess The Smaller Number than {computernumber}---")
            computernumber=random.randint(1,computernumber-1)
        computerattempt+=1

    print(f"Computer takes {computerattempt} attempt to guess number {randomnumber}\n")

    if(userattempt==computerattempt):
        print("Woww...Match Draw")
    elif(userattempt>computerattempt):
        print("Oops...Computer is Winner")
    else:
        print("Yayy..!You are Winner")
print(__name__)

if __name__=="__main__":
    RandomGuessGame()