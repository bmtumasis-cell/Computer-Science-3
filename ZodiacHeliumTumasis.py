#Tumasis, Bleuzette Albrielle Felenash M.
#9-Helium

#Main Function
def main():
    #Declares or indicates the variables needed
    zodiac_signs = [
        "Rat (鼠 / Shǔ)",
        "Ox (牛 / Niú)",
        "Tiger (虎 / Hǔ)",
        "Rabbit(兔 / Tù)",
        "Dragon(龙 / Lóng)",
        "Snake(蛇 / Shé)",
        "Horse(马 / Mǎ)",
        "Goat(羊 / Yáng)",
        "Monkey(猴 / Hóu)",
        "Rooster(鸡 / Jī)",
        "Dog(狗 / Gǒu)",
        "Pig(猪 / Zhū)"
    ]
#Error Handling and asking input from the user. Also loops the question if user had an invalid input
    while True:
        try:
          user_birthyear = int(input("Enter your birth year: "))

          if user_birthyear < 1900:
              print("Invalid year, it should not be earlier than 1900.")
              continue

          break

        except ValueError:
             print("Invalid input. Please enter a valid numerical year.")

#Calculation takes place here to know which year has which zodiac
    index = (user_birthyear - 1900) % 12
    zodiac_sign = zodiac_signs[index]

#Final Output
    print(f"\nYour Chinese Zodiac Sign is : {zodiac_sign}")

#Bonus Feature, calculates lucky numbers based on their birth year
    luckynum1 = (user_birthyear % 9) + 1
    luckynum2 = (index *2) % 10 + 3
    print(f"\n🍀 Bonus: Your lucky numbers are {luckynum1} and {luckynum2}!")

#Calls the function
main()
