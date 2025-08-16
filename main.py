#Breach Bot Starter Code
breachYear = 2019

#Greets user
print("Hey there! I'm Breach Bot.")
userName = input("What is your name?\n")
print("Nice to meet you " + userName)

#Recounts year of breach
todaysYear = input("What year is it?\n")
timePassed = int(todaysYear) - breachYear
print("Wow! That means it has been " + str(timePassed) + " years since the Facebook data breach happened!")

#Introduces breach
print("Would you like to learn about the Facebook 2019 Data Breach?")
giveInfo = input("Type 'yes' or 'no'\n")

#Explains breach
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) breach details, (b) organization's response , or (c) I would like to hear your reflection")
  topic = input()

  if topic.lower() == "a":
    print("Personal information of 533 million Facebook users across 106 countries was stolen from Facebook's database, including full names, email addresses, locations, and phone numbers. Personal information that was stolen was posted to an amateur hacking forum by malicious actors.  ")

  elif topic.lower() == "b":
    print("In August 2019, Facebook found and fixed the issue, confident that an issue like that can no longer happen again and that the same route cannot be used to scrape data. Facebook also decided that they would not inform users individually about the breach. Facebook reached a $5 billion settlement with the U.S Federal Trade Commision for violating the agreement to protect user data. ")
  elif topic.lower() == "c":
      break
  else:
      print("Sorry, I didn't catch that. Choose one of the options listed.")
  
input("Press enter to continue\n")



#Introduces my take
print("\n I'm excited to share my perspective with you! Are you ready to hear my take?")
giveInfo = input("Type 'yes' or 'no'\n")

#Shares my take
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) relation to the CIA Triad, (b)my reaction , or (c) my advice or (d) none")
  topic = input()

  if topic.lower() == "a":
    print("This issue is related to the CIA Triad because the breach violates the 3 pillars of the CIA Triad: Confidentiality, Integrity, and Availability.In terms of confidentiality, the breach violated those terms as data that was assured to be kept private and secure were exposed and collected. In terms of integrity, the data was unaltered or changed despite being exposed. In terms of availability, the app was still able to run despite the breach. ")

  elif topic.lower() == "b":
    print("I was surprised that Facebook officials were not informing users about the breach. Despite the idea that some were affected while others were not, it is important for all users to be aware of what is happening on the platform and what steps to take if it happened to them and if it were to happen again in the future. ")
  elif topic.lower() == "c":
    print("My advice would be to change your passwords if you think you have been involved in a data breach in other to keep your data secure when browsing the internet or on social media platforms. If you were involved, I would advise you to find out what type of information got leaked and immediately change passwords and enable 2FA for extra precaution.")
  elif topic.lower() == "d":
    break
  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")

input("Press enter to continue\n")

#Chatbot ends conversation
print("Thanks for chatting with me, and I hope you learned something new!")
