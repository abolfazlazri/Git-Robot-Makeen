from datetime import datetime

class SplitService:

    @staticmethod
    def creat_split(
            transaction: Transaction,
            ):

        shared_transaction = SharedTransaction(
            transaction_id = transaction.id,
            created_at = datetime.now(),
        )

        # TODO: repository
        return shared_transaction

    def calculate_shared(
            self: "User",
            transaction: Transaction,
            participant: list["User"],
            ):

        shared_amount = transaction.amount / (len(participant) + 1)

        shared_item = SharedTransactionItem(
            transaction_id = transaction.id,
            user_id = self.id,
            amount = shared_amount,
            status = "paid"
        )
        # TODO: repository

        for user in participant:
            shared_item = SharedTransactionItem(
                transaction_id = transaction.id,
                user_id = user.id,
                amount = shared_amount,
                status = "pending"
            )
            # TODO: repository
