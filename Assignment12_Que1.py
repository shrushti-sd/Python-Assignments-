def Display(Character):
    vowels = "aeiou"
    return Character in vowels

def main():
    Character = (input("Enter a character :"))
    
    if Display(Character):
        print("vowel")
    else:
        print("consonant")

    Ans = Display(Character)
    

if __name__=="__main__":
    main()