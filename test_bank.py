import bank

def test_bank_output(capsys):
    # Call main function from bank.py
    bank.main()

    # Capture printed output
    captured = capsys.readouterr()

    # Check expected text in output
    assert "Bank Details Result" in captured.out
    assert "Local Bank Account" in captured.out
