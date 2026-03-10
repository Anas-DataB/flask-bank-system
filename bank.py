import json
import random
import string
import re
from pathlib import Path
from datetime import datetime


class Bank:
    database = "data.json"
    data = []

    # Load database
    try:
        if Path(database).exists():
            with open(database, 'r') as fs:
                data = json.load(fs)
        else:
            data = []
    except Exception as err:
        print(f"Exception occurred: {err}")
        data = []

    # Save database
    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            json.dump(cls.data, fs, indent=4)

    # Generate unique account number
    @classmethod
    def __generate_account_number(cls):
        while True:
            # Format: XX-XXXX-XX (e.g., AB-1234-CD)
            letters1 = ''.join(random.choices(string.ascii_uppercase, k=2))
            numbers = ''.join(random.choices(string.digits, k=4))
            letters2 = ''.join(random.choices(string.ascii_uppercase, k=2))
            acc_number = f"{letters1}-{numbers}-{letters2}"
            
            # Check if unique
            if not any(acc['accountNo.'] == acc_number for acc in cls.data):
                return acc_number

    # Validate email
    @staticmethod
    def validate_email(email):
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    # Validate PIN
    @staticmethod
    def validate_pin(pin):
        pin_str = str(pin)
        return len(pin_str) == 4 and pin_str.isdigit()

    # Create account
    def create_account(self, name, age, email, pin):
        try:
            # Validation
            if age < 18:
                return {"success": False, "message": "❌ Age must be 18 or above"}

            if not self.validate_email(email):
                return {"success": False, "message": "❌ Invalid email format"}

            if not self.validate_pin(pin):
                return {"success": False, "message": "❌ PIN must be exactly 4 digits"}

            # Check if email already exists
            if any(acc['email'].lower() == email.lower() for acc in Bank.data):
                return {"success": False, "message": "❌ Email already registered"}

            # Generate account number
            account_number = self.__generate_account_number()

            info = {
                "name": name.strip().title(),
                "age": age,
                "email": email.lower(),
                "pin": int(pin),
                "accountNo.": account_number,
                "balance": 0,
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "transactions": []
            }

            Bank.data.append(info)
            Bank.__update()

            return {
                "success": True, 
                "message": f"✅ Account created successfully!\nAccount Number: {account_number}",
                "account": account_number
            }

        except Exception as e:
            return {"success": False, "message": f"❌ Error: {str(e)}"}

    # Deposit money
    def deposit_money(self, accnumber, pin, amount):
        try:
            # Find account
            account = None
            for acc in Bank.data:
                if acc["accountNo."] == accnumber and acc["pin"] == int(pin):
                    account = acc
                    break

            if not account:
                return {"success": False, "message": "❌ Invalid account number or PIN"}

            # Validate amount
            if amount <= 0:
                return {"success": False, "message": "❌ Amount must be positive"}

            if amount > 50000:
                return {"success": False, "message": "❌ Maximum deposit limit is ₹50,000"}

            # Process deposit
            account["balance"] += amount
            
            # Add transaction record
            transaction = {
                "type": "DEPOSIT",
                "amount": amount,
                "balance": account["balance"],
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            if "transactions" not in account:
                account["transactions"] = []
            account["transactions"].append(transaction)

            Bank.__update()

            return {
                "success": True,
                "message": f"✅ ₹{amount:,} deposited successfully!\nNew Balance: ₹{account['balance']:,}",
                "balance": account["balance"]
            }

        except Exception as e:
            return {"success": False, "message": f"❌ Error: {str(e)}"}

    # Withdraw money
    def withdraw_money(self, accnumber, pin, amount):
        try:
            # Find account
            account = None
            for acc in Bank.data:
                if acc["accountNo."] == accnumber and acc["pin"] == int(pin):
                    account = acc
                    break

            if not account:
                return {"success": False, "message": "❌ Invalid account number or PIN"}

            # Validate amount
            if amount <= 0:
                return {"success": False, "message": "❌ Amount must be positive"}

            if amount > account["balance"]:
                return {
                    "success": False, 
                    "message": f"❌ Insufficient balance!\nAvailable: ₹{account['balance']:,}"
                }

            if amount > 25000:
                return {"success": False, "message": "❌ Maximum withdrawal limit is ₹25,000"}

            # Process withdrawal
            account["balance"] -= amount
            
            # Add transaction record
            transaction = {
                "type": "WITHDRAWAL",
                "amount": amount,
                "balance": account["balance"],
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            if "transactions" not in account:
                account["transactions"] = []
            account["transactions"].append(transaction)

            Bank.__update()

            return {
                "success": True,
                "message": f"✅ ₹{amount:,} withdrawn successfully!\nNew Balance: ₹{account['balance']:,}",
                "balance": account["balance"]
            }

        except Exception as e:
            return {"success": False, "message": f"❌ Error: {str(e)}"}

    # Show account details
    def show_details(self, accnumber, pin):
        try:
            # Find account
            account = None
            for acc in Bank.data:
                if acc["accountNo."] == accnumber and acc["pin"] == int(pin):
                    account = acc
                    break

            if not account:
                return {"success": False, "message": "❌ Invalid account number or PIN"}

            # Return account details (without PIN)
            account_copy = account.copy()
            del account_copy["pin"]
            
            # Get last 5 transactions
            transactions = account.get("transactions", [])[-5:]
            
            return {
                "success": True,
                "data": account_copy,
                "transactions": transactions
            }

        except Exception as e:
            return {"success": False, "message": f"❌ Error: {str(e)}"}

    # Update details
    def update_details(self, accnumber, pin, name=None, email=None, new_pin=None):
        try:
            # Find account
            account = None
            for acc in Bank.data:
                if acc["accountNo."] == accnumber and acc["pin"] == int(pin):
                    account = acc
                    break

            if not account:
                return {"success": False, "message": "❌ Invalid account number or PIN"}

            changes = []

            # Update name
            if name and name.strip():
                old_name = account["name"]
                account["name"] = name.strip().title()
                changes.append(f"Name: {old_name} → {account['name']}")

            # Update email
            if email and email.strip():
                if not self.validate_email(email):
                    return {"success": False, "message": "❌ Invalid email format"}
                if any(acc['email'].lower() == email.lower() and acc['accountNo.'] != accnumber for acc in Bank.data):
                    return {"success": False, "message": "❌ Email already in use"}
                old_email = account["email"]
                account["email"] = email.lower()
                changes.append(f"Email: {old_email} → {account['email']}")

            # Update PIN
            if new_pin:
                if not self.validate_pin(new_pin):
                    return {"success": False, "message": "❌ PIN must be exactly 4 digits"}
                account["pin"] = int(new_pin)
                changes.append("PIN changed successfully")

            if changes:
                Bank.__update()
                return {
                    "success": True,
                    "message": "✅ Account updated successfully!\n" + "\n".join(changes)
                }
            else:
                return {"success": False, "message": "No changes provided"}

        except Exception as e:
            return {"success": False, "message": f"❌ Error: {str(e)}"}

    # Delete account
    def delete_account(self, accnumber, pin):
        try:
            # Find account
            account_index = None
            for i, acc in enumerate(Bank.data):
                if acc["accountNo."] == accnumber and acc["pin"] == int(pin):
                    account_index = i
                    break

            if account_index is None:
                return {"success": False, "message": "❌ Invalid account number or PIN"}

            # Remove account
            deleted_account = Bank.data.pop(account_index)
            Bank.__update()

            return {
                "success": True,
                "message": f"✅ Account {deleted_account['accountNo.']} deleted successfully"
            }

        except Exception as e:
            return {"success": False, "message": f"❌ Error: {str(e)}"}

    # Get account summary
    def get_summary(self, accnumber, pin):
        try:
            # Find account
            account = None
            for acc in Bank.data:
                if acc["accountNo."] == accnumber and acc["pin"] == int(pin):
                    account = acc
                    break

            if not account:
                return {"success": False, "message": "❌ Invalid account number or PIN"}

            # Calculate statistics
            transactions = account.get("transactions", [])
            total_deposits = sum(t["amount"] for t in transactions if t["type"] == "DEPOSIT")
            total_withdrawals = sum(t["amount"] for t in transactions if t["type"] == "WITHDRAWAL")
            
            return {
                "success": True,
                "data": {
                    "name": account["name"],
                    "account": account["accountNo."],
                    "balance": account["balance"],
                    "total_deposits": total_deposits,
                    "total_withdrawals": total_withdrawals,
                    "transaction_count": len(transactions),
                    "created_at": account.get("created_at", "N/A")
                }
            }

        except Exception as e:
            return {"success": False, "message": f"❌ Error: {str(e)}"}