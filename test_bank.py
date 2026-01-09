import subprocess
import sys


def test_default_values():
    result = subprocess.run(
        [sys.executable, "bank_details.py"],
        capture_output=True,
        text=True
    )

    assert "no input given - using default values:" in result.stdout
    assert "Local Bank Account" in result.stdout


def test_local_bank_account():
    result = subprocess.run(
        [
            sys.executable,
            "bank_details.py",
            "swathi",
            "1234567890",
            "SBI",
            "Hubballi",
            "auto"
        ],
        capture_output=True,
        text=True
    )

    assert "Local Bank Account" in result.stdout


def test_non_local_bank_account():
    result = subprocess.run(
        [
            sys.executable,
            "bank_details.py",
            "Ravi",
            "1234567890",
            "SBI",
            "Bangalore",
            "auto"
        ],
        capture_output=True,
        text=True
    )

    assert "Non-Local Bank Account" in result.stdout
Test_bank.py