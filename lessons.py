LESSONS = [
    {
        "id": "l1",
        "title": "Variables — Dabbe jisme cheezein rakhte ho 📦",
        "intro": "Variable matlab naam wala dabba. Usme kuch bhi rakh do — naam, number, kuch bhi. Baad me naam lekar nikaal lo.",
        "code": '''name = "Rahul"
age = 21
print("Hello", name)
print("Age:", age)''',
        "lines": [
            ("name = \"Rahul\"",
             "Ek dabba banaya jiska naam `name` hai, usme `\"Rahul\"` daal diya. Quotes ka matlab — ye TEXT hai. 🏷️"),
            ("age = 21",
             "Dusra dabba `age`, usme 21 daala. Yahan quotes nahi — kyunki ye NUMBER hai, text nahi. Number pe maths kar sakte ho, text pe nahi."),
            ("print(\"Hello\", name)",
             "`print()` matlab 'bhai ye screen pe dikha de'. Output: `Hello Rahul` 🗣️"),
            ("print(\"Age:\", age)",
             "Same cheez, par is baar age wala dabba khola. Output: `Age: 21`"),
        ],
        "try_this": "Apna naam daal ke dekho! Aur ek naya variable banao: `city = \"Delhi\"`",
        "quiz": {
            "question": "Agar hum likhein `score = \"100\"`, toh Python isko kya samjhega?",
            "options": [
                "Number (Maths kar sakte hain)",
                "Text/String (Quotes lagaye hain bhai)",
                "Error dega",
                "Python khud confuse ho jayega"
            ],
            "correct": 1,
            "explanation": "Quotes `\" \"` ke andar kuch bhi likho — even number — Python usko plain TEXT (string) manta hai. Maths ke liye quotes mat lagao!"
        }
    },
    {
        "id": "l2",
        "title": "If-Else — Zindagi ke faisle 🤔",
        "intro": "Computer se decision karwana hai? If-else use karo. 'Agar barish ho rahi hai toh chhata lo, warna mat lo'.",
        "code": '''marks = 75

if marks >= 40:
    print("Pass ho gaye! 🎉")
else:
    print("Agli baar pakka 💪")''',
        "lines": [
            ("marks = 75", "Ek dabba `marks`, usme 75."),
            ("if marks >= 40:",
             "Sawaal pucha — 'marks 40 ya usse zyada hai kya?' `>=` matlab 'bada ya barabar'."),
            ("    print(\"Pass ho gaye! 🎉\")",
             "⚠️ 4 spaces ka indent! Ye tabhi chalega jab condition TRUE ho."),
            ("else:", "Agar condition false nikli toh ye wala chalega."),
            ("    print(\"Agli baar pakka 💪\")", "Else ka code block."),
        ],
        "try_this": "`marks` ko 35 kar ke Run dabao!",
        "quiz": {
            "question": "Agar `marks = 40` ho, toh kya output aayega?",
            "options": [
                "Agli baar pakka 💪",
                "Pass ho gaye! 🎉",
                "Dono print honge",
                "Kuch print nahi hoga"
            ],
            "correct": 1,
            "explanation": "`>=` ka matlab hota hai 'bada YA barabar'. Kyunki 40 barabar hai 40 ke, isliye 'Pass ho gaye!' chalega!"
        }
    },
    {
        "id": "l3",
        "title": "Loops — Ek hi kaam baar baar 🔁",
        "intro": "Same line 10 baar likhna bewaqoofi hai. Loop bolo, Python thakne wala nahi.",
        "code": '''for i in range(5):
    print("Number:", i)

print("Loop khatam!")''',
        "lines": [
            ("for i in range(5):",
             "`range(5)` deta hai 0, 1, 2, 3, 4. Har number baari-baari `i` me aayega."),
            ("    print(\"Number:\", i)",
             "Ye 5 baar chalega. Indented hai isliye loop ke andar hai."),
            ("print(\"Loop khatam!\")",
             "Bahar hai, sirf 1 baar chalega end me."),
        ],
        "try_this": "`range(5)` ko `range(3)` karke run karo.",
        "quiz": {
            "question": "`range(4)` loop chalane pe `i` ki aakhiri value kya hogi?",
            "options": ["4", "3", "5", "0"],
            "correct": 1,
            "explanation": "Python counting 0 se start karta hai! Toh `range(4)` ka matlab: 0, 1, 2, 3. Total 4 baar chala, par aakhiri number 3 hoga!"
        }
    },
]