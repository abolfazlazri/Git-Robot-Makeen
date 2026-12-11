class AuthService:

    def authenticate(
            self,
            username: str,
            password: str,
            tel_id: str,
            firstname: str,
            balance: float = 0
            ):
        # TODO: repository
        user = self.db.get_user(username)

        if user:
            if user.password == password:
                return user

            else:
                return "invalid password"

        else:
            # TODO: repository
            new_user = self.db.create_user(
                username,
                password,
                balance,
                tel_id,
                firstname
            )

            return new_user