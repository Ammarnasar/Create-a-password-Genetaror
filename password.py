# استدعاء مكتبة random لاختيار عناصر عشوائية
import random
# القوائم (Lists) اللي فيها الأحرف والأرقام والرموز

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
# رسالة ترحيب

print("Welcome to the PyPassword Generator!")
# هنا بسأل المستخدم كم حرف، كم رمز، وكم رقم بده يحط بالباسوورد

nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input("How many symbols would you like?\n"))
nr_numbers = int(input("How many numbers would you like?\n"))

# Easy Level
# متغير فارغ رح نخزن فيه الباسوورد

#password = ""
#4 1 2 3  range(0, 4)
# رح نضيف الأحرف المطلوبة (عددها nr_letters)

#for char in range(0, nr_letters):
    #password += random.choice(letters)     #كل مرة يختار حرف عشوائي من القائمة letters

#for char in range(0, nr_symbols):
   # password += random.choice(symbols)      #يختار رمز عشوائي من القائمة symbols

#for char in range(0, nr_numbers):
#    password += random.choice(numbers)       #يختار رقم عشوائي من القائمة numbers
# في الآخر نطبع الباسوورد الناتج

#print(password)

#Hard level 
password_list = []

for char in range(0, nr_letters):
    password_list.append (random.choice(letters))     #كل مرة يختار حرف عشوائي من القائمة letters

for char in range(0, nr_symbols):
    password_list.append(random.choice(symbols))      #يختار رمز عشوائي من القائمة symbols

for char in range(0, nr_numbers):
    password_list.append(random.choice(numbers))       #يختار رقم عشوائي من القائمة numbers

print(password_list)
random.shuffle(password_list)
print(password_list)

password = ""
for char in password_list:
    password += char
print(f"Your password is: {password}")