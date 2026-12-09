class AuthService:

    def authenticate(self, account_number: int, password: str, balance: float = 0):

        account = self.db.get_account(account_number)

        if account:
            if account.password == password:
                return account

            else:
                return "invalid password"

        else:
            new_account = self.db.create_account(
                account_number,
                password,
                balance
            )

            return new_account