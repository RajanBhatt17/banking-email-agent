from fastapi import FastAPI

app = FastAPI()


@app.get("/validate-account/{account_number}")
def validate_account(account_number: str):

    if account_number == "1234567890":

        return {
            "status": "VALID"
        }

    return {
        "status": "INVALID"
    }


@app.get("/validate-card/{card_number}")
def validate_card(card_number: str):

    if card_number == "456789012345":

        return {
            "status": "VALID"
        }

    return {
        "status": "INVALID"
    }


@app.get("/account-balance/{account_number}")
def account_balance(account_number: str):

    return {

        "account_number":
            account_number,

        "balance":
            125000
    }


@app.get("/card-transactions/{card_number}")
def card_transactions(card_number: str):

    return {

        "card_number":
            card_number,

        "transactions": [

            {
                "merchant":
                    "Amazon",

                "amount":
                    2500
            },

            {
                "merchant":
                    "Flipkart",

                "amount":
                    1200
            }
        ]
    }


@app.get("/statement/{period}")
def statement(period: str):

    return {

        "period":
            period,

        "statement_file":
            f"{period}.pdf"
    }