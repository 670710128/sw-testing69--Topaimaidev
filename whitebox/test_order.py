from ordere import determine_order

def test_good_credit_sufficient_stock():
  assert determine_order("Good", "No", "Sufficient") == "Accept"

def test_good_credit_insufficient_stock():
  assert determine_order("Good", "No", "Insufficient") == "Wait"
