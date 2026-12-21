age = int(input("What is your age? "))
can_swim = input("Can you swim 25 meters? (yes/no): ").strip().lower()
adult_here = input("Is an adult with you? (yes/no): ").strip().lower()

print("\n---< ᴇɴᴛʀʏ ᴅᴇᴄɪꜱɪᴏɴ >---")
print("-" * 25)

if age < 4:
    print("Age Group: Toddler")
elif age < 12:
    print("Age Group: Child")
elif age < 18:
    print("Age Group: Teen")
else:
    print("Age Group: Adult")

if can_swim == "yes" and adult_here == "yes":
    print("Deep pool : Allowed - you can swim and an adult is with you.")

if age < 12 or can_swim == "no":
    print("Shallow end: Stay in the shallow end today.")

if not (adult_here == "yes"):
    print("Reminder: No adult with you - tell the lifeguard.")

if can_swim != "yes" and can_swim != "no":
    print("Input error: Please answer the swimming question with yes or no.")
