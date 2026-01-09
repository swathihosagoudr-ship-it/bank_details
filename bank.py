def main():
    name = "Swathi"
    account_no = 1234567890
    city = "Hubballi"

    if city.lower() == "hubballi":
        account_status = "Local Bank Account"
    else:
        account_status = "Non-Local Bank Account"

    print("Bank Details Result")
    print("name :", name)
    print("account no :", account_no)
    print("city :", city)
    print("account status :", account_status)

if __name__ == "__main__":
    main()
