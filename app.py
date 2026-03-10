from flask import Flask, render_template, request, session, redirect, url_for
from bank import Bank
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
bank = Bank()


# Home Page
@app.route("/")
def home():
    return render_template("home.html")


# Create Account
@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        try:
            name = request.form["name"]
            age = int(request.form["age"])
            email = request.form["email"]
            pin = request.form["pin"]  # Keep as string for validation

            result = bank.create_account(name, age, email, pin)

            if result["success"]:
                return render_template("create.html", success=True, result=result["message"])
            else:
                return render_template("create.html", error=result["message"])

        except ValueError:
            return render_template("create.html", error="❌ Invalid input format")
        except Exception as e:
            return render_template("create.html", error=f"❌ Error: {str(e)}")

    return render_template("create.html")


# Deposit Money
@app.route("/deposit", methods=["GET", "POST"])
def deposit():
    if request.method == "POST":
        try:
            acc = request.form["account"]
            pin = request.form["pin"]
            amount = int(request.form["amount"])

            result = bank.deposit_money(acc, pin, amount)

            if result["success"]:
                return render_template("deposit.html", success=True, result=result["message"])
            else:
                return render_template("deposit.html", error=result["message"])

        except ValueError:
            return render_template("deposit.html", error="❌ Please enter valid amount")
        except Exception as e:
            return render_template("deposit.html", error=f"❌ Error: {str(e)}")

    return render_template("deposit.html")


# Withdraw Money
@app.route("/withdraw", methods=["GET", "POST"])
def withdraw():
    if request.method == "POST":
        try:
            acc = request.form["account"]
            pin = request.form["pin"]
            amount = int(request.form["amount"])

            result = bank.withdraw_money(acc, pin, amount)

            if result["success"]:
                return render_template("withdraw.html", success=True, result=result["message"])
            else:
                return render_template("withdraw.html", error=result["message"])

        except ValueError:
            return render_template("withdraw.html", error="❌ Please enter valid amount")
        except Exception as e:
            return render_template("withdraw.html", error=f"❌ Error: {str(e)}")

    return render_template("withdraw.html")


# Account Details
@app.route("/details", methods=["GET", "POST"])
def details():
    if request.method == "POST":
        try:
            acc = request.form["account"]
            pin = request.form["pin"]

            result = bank.show_details(acc, pin)

            if result["success"]:
                return render_template("details.html", success=True, data=result["data"], 
                                     transactions=result.get("transactions", []))
            else:
                return render_template("details.html", error=result["message"])

        except Exception as e:
            return render_template("details.html", error=f"❌ Error: {str(e)}")

    return render_template("details.html")


# Update Account
@app.route("/update", methods=["GET", "POST"])
def update():
    if request.method == "POST":
        try:
            acc = request.form["account"]
            pin = request.form["pin"]
            name = request.form.get("name", "")
            email = request.form.get("email", "")
            new_pin = request.form.get("new_pin", "")

            # Only send non-empty values
            kwargs = {"accnumber": acc, "pin": pin}
            if name:
                kwargs["name"] = name
            if email:
                kwargs["email"] = email
            if new_pin:
                kwargs["new_pin"] = new_pin

            result = bank.update_details(**kwargs)

            if result["success"]:
                return render_template("update.html", success=True, result=result["message"])
            else:
                return render_template("update.html", error=result["message"])

        except Exception as e:
            return render_template("update.html", error=f"❌ Error: {str(e)}")

    return render_template("update.html")


# Delete Account
@app.route("/delete", methods=["GET", "POST"])
def delete():
    if request.method == "POST":
        try:
            acc = request.form["account"]
            pin = request.form["pin"]

            result = bank.delete_account(acc, pin)

            if result["success"]:
                return render_template("delete.html", success=True, result=result["message"])
            else:
                return render_template("delete.html", error=result["message"])

        except Exception as e:
            return render_template("delete.html", error=f"❌ Error: {str(e)}")

    return render_template("delete.html")


# Account Summary
@app.route("/summary", methods=["GET", "POST"])
def summary():
    if request.method == "POST":
        try:
            acc = request.form["account"]
            pin = request.form["pin"]

            result = bank.get_summary(acc, pin)

            if result["success"]:
                return render_template("summary.html", success=True, data=result["data"])
            else:
                return render_template("summary.html", error=result["message"])

        except Exception as e:
            return render_template("summary.html", error=f"❌ Error: {str(e)}")

    return render_template("summary.html")


if __name__ == "__main__":
    app.run(debug=True)