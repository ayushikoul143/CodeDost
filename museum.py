ERRORS = [
    {
        "name": "IndentationError",
        "tagline": "Python ko spacing ka severe OCD hai 📏",
        "desc": "Baaki languages me `{}` brackets hote hain, par Python line ke aage ke space (spaces/tabs) se samajhta hai ki kaun kiske andar hai. Ek space bhi aage peeche hua toh chillane lagta hai.",
        "bad_code": '''def chai():
print("Chai ready!")  # ❌ Space dena bhool gaye!''',
        "fix_code": '''def chai():
    print("Chai ready!")  # ✅ 4 spaces (Tab) andar khisko!''',
        "gyaan": "Rule of thumb: Jab bhi colon `:` lagao, agli line ko 4 space andar push kar do."
    },
    {
        "name": "NameError",
        "tagline": "Bhai ye kaun hai? Pehle milwaya toh tha nahi! 🤷‍♂️",
        "desc": "Tum kisi aise variable ka naam use kar rahe ho jo Python ne kabhi dekha hi nahi. Ya toh dabba banaya nahi, ya spelling mistake kar di.",
        "bad_code": '''my_naam = "Aman"
print(my_naammm)  # ❌ Spelling mistake!''',
        "fix_code": '''my_naam = "Aman"
print(my_naam)    # ✅ Jo dabba banaya, wahi naam use karo!''',
        "gyaan": "Python case-sensitive bhi hai. `Name` aur `name` do alag log hain."
    },
    {
        "name": "TypeError",
        "tagline": "Aam aur Chappal ko add karne ki koshish 🥭👞",
        "desc": "Tum do aisi cheezon ko mix kar rahe ho jo sath nahi jaa sakti. Jaise Text ke sath seedha Number add karna.",
        "bad_code": '''age = 21
print("Meri age hai " + age)  # ❌ Text + Number nahi hota!''',
        "fix_code": '''age = 21
print(f"Meri age hai {age}")  # ✅ f-string use karo, sab fit!
# ya fir: print("Meri age hai", age)''',
        "gyaan": "F-strings (`f\"...{var}...\"`) Python ka magic glue hai. Isko use karo, TypeError se bacho."
    },
    {
        "name": "SyntaxError",
        "tagline": "Python ki grammar ki dhajjiyan uda di 📝",
        "desc": "Tumne Python ke rules hi tod diye. Jaise quote khola par band nahi kiya, ya `if` ke aage colon `:` lagana bhool gaye.",
        "bad_code": '''if 5 > 2
    print("Sach!")  # ❌ Upar colon ':' kahan gaya?''',
        "fix_code": '''if 5 > 2:
    print("Sach!")  # ✅ Colon lagao!''',
        "gyaan": "Syntax error ka matlab computer tumhari baat samajh hi nahi pa raha. Colon aur quotes pehle check karo."
    },
    {
        "name": "ZeroDivisionError",
        "tagline": "Maths ke teacher ki aatma naraz ho gayi ♾️",
        "desc": "Kisi bhi number ko 0 se divide nahi kiya ja sakta. Ye infinity ban jaata hai aur computer confuse hoke haath khade kar deta hai.",
        "bad_code": '''pizza = 8
dost = 0
har_ek_ko = pizza / dost  # ❌ 0 dost me pizza kaise batega?''',
        "fix_code": '''pizza = 8
dost = 0
if dost > 0:
    har_ek_ko = pizza / dost
else:
    print("Koi dost hi nahi hai, pura pizza mera! 🍕")''',
        "gyaan": "Divide karne se pehle check kar lo ki denominator zero toh nahi hai."
    }
]