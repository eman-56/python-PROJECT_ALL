def main():
 # Anton's age is given as 21 years old
    anton : int = 21  
 # Beth is 6 years older than Anton, so add 6 to Anton's age to get Beth's
    beth : int = 6 + anton  
 # Chen is 20 years older than Beth, so add 20 to Beth's age to get Chen's
    chen : int = 20 + beth  
    drew : int= chen + anton
 # Ethan is the same age as Chen, so set Ethan's age equal to Chen's
    ethan : int = chen  

   # Print out all of the ages!
    print("Anton is " + str(anton))
    print("Beth is " + str(beth))
    print("Chen is " + str(chen))
    print("Drew is " + str(drew))
    print("Ethan is " + str(ethan))


# There is no need to edit code beyond this point

if __name__ == '__main__':
    main()