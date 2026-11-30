 Social Media Scam Detector Using Python

 📌 Project Overview

The **Social Media Scam Detector** is a Python-based application that identifies potentially suspicious messages using predefined scam-related keywords.

It helps users identify possible online scams, banking fraud messages, fake offers, and suspicious links. The application scans the entered message, detects suspicious words, calculates a risk percentage, and displays a warning based on the risk score.

 🎯 Objectives

- To identify suspicious messages using scam-related keywords.
- To detect possible banking scams and fake offers.
- To calculate the risk percentage of a message.
- To create awareness about online scams.
- To maintain the history of scanned messages.

 ⚙️ Technologies Used

- Programming Language: Python
- Concepts: Object-Oriented Programming (OOP)
- Concepts Used: Classes, Objects, Constructors, Functions, Lists, Loops, Conditional Statements, String Methods, and Exception-free input handling.
- Platform: Python IDLE

 🚀 Features

1. Message Scanning: Checks user-entered messages for suspicious keywords.
2. Keyword Detection: Identifies words related to scams.
3. Risk Score Calculation: Calculates the risk percentage based on detected keywords.
4. Warning System: Displays warnings according to the risk score.
5. Scan History: Stores and displays previously scanned messages.
6. User-Friendly Menu: Provides options to check messages, view history, and exit.

 🔍 Types of Scams Detected

 1. Banking Scams
- Bank details
- Credit card
- Debit card
- OTP
- Password
- CVV
- Update KYC
- Account blocked

 2. Fake Offers and Links
- Free money
- Won
- Prize
- Click here
- Claim now
- Limited offer
- Free recharge
- Cashback offer
- Download now

 🛠️ How It Works

1. The user starts the application.
2. The application displays a menu.
3. The user selects the Check Message option.
4. The user enters a message.
5. The system converts the message into lowercase.
6. It compares the message with predefined scam keywords.
7. It calculates the risk score.
8. It displays suspicious words and a warning message.
9. The scanned message is stored in the history.

 📊 Risk Score Calculation

The application calculates the risk score based on the number of suspicious keywords found.

Formula:

Risk Score = Number of Detected Keywords × 20

The maximum risk score is 100%.

| Risk Score | Result |
|---|---|
| 0% | No known scam keywords found |
| 1%–39% | Be Careful |
| 40%–100% | Possible Scam Message |

 💻 How to Run the Project

Step 1: Install Python on your computer.

Step 2: Clone the GitHub repository.

```
git clone https://github.com/your-username/social-media-scam-detector.git
```

Step 3: Open the project folder.

```
cd social-media-scam-detector
```

Step 4: Run the Python file.

```
python scam_detector.py
```

Step 5: Select an option from the menu and enter a message to scan.

 📷 Sample Output

```text
===== SOCIAL MEDIA SCAM DETECTOR =====

1. Check Message
2. View History
3. Exit

Enter your choice: 1

Enter your message:
Congratulations! You won a free prize.
Click here to claim now.

----- SCAN RESULT -----

Suspicious Words:
['won', 'prize', 'click here', 'claim now']

Risk Score: 80 %

Warning: Possible Scam Message!
```

✅ Advantages

- Easy to use and understand.
- Quickly identifies known suspicious keywords.
- Helps users become aware of possible online scams.
- Automatically calculates a risk score.
- Maintains scanned message history.
- Developed using basic Python concepts.
- Helps identify common banking and fake-offer messages.

 🔮 Future Enhancements

- Integrate Machine Learning to improve scam detection.
- Detect suspicious URLs and phishing links.
- Add a graphical user interface (GUI).
- Support multiple languages.
- Store scan history in a database.
- Integrate real-time social media message scanning.
- Improve detection accuracy using Natural Language Processing (NLP).

⚠️ Limitations

- Detects only predefined scam keywords.
- May not identify new or unknown scam messages.
- Legitimate messages may sometimes be flagged.
- Does not verify URLs or sender identities.
- Risk scores are based only on keyword matching.

📜 Conclusion

The Social Media Scam Detector is a simple Python application that helps users identify potentially suspicious messages. It detects scam-related keywords, calculates a risk score, and displays warnings. This project demonstrates the practical use of Python programming and Object-Oriented Programming concepts while promoting awareness of online scams.
