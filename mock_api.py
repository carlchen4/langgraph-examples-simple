fee = {"cif": "123456789", "fee_amount": 200.0, "approved": True}

def get_fee(cif):
    # Mock implementation of fee calculation based on CIF
    if fee["cif"] == cif:
        return fee["fee_amount"]
    return ValueError("CIF not found")

