# همه مدل‌ها باید با هم بارگذاری شوند تا SQLAlchemy رابطه‌ها را پیدا کند.
from models.user import User
from models.transaction import Transaction
from models.shared_transaction import SharedTransaction
from models.shared_transaction_item import SharedTransactionItem
from models.group import Group
from models.group_member import GroupMember
