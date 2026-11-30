class ScamDetector:

    def __init__(self):
        self.scam_words = [
            "free money", "won", "prize",
            "urgent", "click here", "claim now",
            "bank details", "otp", "password",
            "lottery", "limited offer",

            #banking scam
            "bank details", "credit card", "debit card",
            "otp", "password", "cvv", "pin number",
            "update kyc", "account blocked",
            "account suspended",
            
            # Fake offers and links
            "click here", "click this link",
            "claim now", "limited offer",
            "free recharge", "cashback offer",
            "exclusive offer", "download now"
        ]

        self.history = []

    def check_message(self, message):
        message = message.lower()
        found_words = []

        for word in self.scam_words:
            if word in message:
                found_words.append(word)

        risk = len(found_words) * 20

        if risk > 100:
            risk = 100

        print("\n----- SCAN RESULT -----")
        print("Message:", message)

        if found_words:
            print("Suspicious Words:", found_words)
        else:
            print("Suspicious Words: None")

        print("Risk Score:", risk, "%")

        if risk >= 40:
            print("Warning: Possible Scam Message!")
        elif risk > 0:
            print("Warning: Be Careful!")
        else:
            print("Result: No known scam keywords found.")

        self.history.append(message)

    def show_history(self):
        print("\n----- SCAN HISTORY -----")

        if not self.history:
            print("No messages scanned.")
        else:
            for i, msg in enumerate(self.history, 1):
                print(i, ".", msg)

    def start(self):
        while True:
            print("\n===== SOCIAL MEDIA SCAM DETECTOR =====")
            print("1. Check Message")
            print("2. View History")
            print("3. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                message = input("Enter your message: ")
                self.check_message(message)

            elif choice == "2":
                self.show_history()

            elif choice == "3":
                print("Thank you for using Scam Detector!")
                break

            else:
                print("Invalid choice! Try again.")


# Create object
detector = ScamDetector()

# Start application
detector.start()
