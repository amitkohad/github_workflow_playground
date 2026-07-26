import unittest
from itertools import count

from fastapi import HTTPException

from src.api import accounts


class AccountsTests(unittest.TestCase):
    def setUp(self) -> None:
        accounts.accounts.clear()
        accounts.account_ids = count(1)

    def test_create_account_stores_and_returns_account(self) -> None:
        created = accounts.create_account(
            accounts.AccountCreate(name="Ada Lovelace", email="ada@example.com")
        )

        self.assertEqual(created.id, 1)
        self.assertEqual(created.name, "Ada Lovelace")
        self.assertEqual(created.email, "ada@example.com")
        self.assertEqual(accounts.accounts[created.id], created)

    def test_update_account_changes_only_supplied_fields(self) -> None:
        created = accounts.create_account(
            accounts.AccountCreate(name="Ada Lovelace", email="ada@example.com")
        )

        updated = accounts.update_account(
            created.id, accounts.AccountUpdate(email="ada@new-example.com")
        )

        self.assertEqual(updated.id, created.id)
        self.assertEqual(updated.name, "Ada Lovelace")
        self.assertEqual(updated.email, "ada@new-example.com")
        self.assertEqual(accounts.accounts[created.id], updated)

    def test_update_missing_account_returns_not_found(self) -> None:
        with self.assertRaises(HTTPException) as error:
            accounts.update_account(999, accounts.AccountUpdate(name="Unknown"))

        self.assertEqual(error.exception.status_code, 404)
        self.assertEqual(error.exception.detail, "Account not found")

    def test_delete_account_removes_account(self) -> None:
        created = accounts.create_account(
            accounts.AccountCreate(name="Ada Lovelace", email="ada@example.com")
        )

        result = accounts.delete_account(created.id)

        self.assertIsNone(result)
        self.assertNotIn(created.id, accounts.accounts)

    def test_delete_missing_account_returns_not_found(self) -> None:
        with self.assertRaises(HTTPException) as error:
            accounts.delete_account(999)

        self.assertEqual(error.exception.status_code, 404)
        self.assertEqual(error.exception.detail, "Account not found")

    def test_account_name_and_email_cannot_be_empty(self) -> None:
        with self.assertRaises(ValueError):
            accounts.AccountCreate(name="", email="ada@example.com")

        with self.assertRaises(ValueError):
            accounts.AccountCreate(name="Ada Lovelace", email="")


if __name__ == "__main__":
    unittest.main()
