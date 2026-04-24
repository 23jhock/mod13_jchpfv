from datetime import datetime

def validate(label, value, constraint_type):

    is_valid = False
    
    if constraint_type == "symbol":
        is_valid = value.isalpha() and value.isupper() and 1 <= len(value) <= 7
        
    elif constraint_type == "chart":
        is_valid = value in ["1", "2"]
        
    elif constraint_type == "series":
        is_valid = value in ["1", "2", "3", "4"]
        
    elif constraint_type == "date":
        try:
            datetime.strptime(value, "%Y-%m-%d")
            is_valid = True
        except ValueError:
            is_valid = False

    status = "PASS" if is_valid else "FAIL"
    print(f"Testing {label:12} ['{value}']: {status}")
    return is_valid

def run_unit_tests(): 
    test_cases = [
        ("Symbol", "AAPL", "symbol"),        # Valid
        ("Symbol", "aapl", "symbol"),        # Invalid
        ("Chart Type", "1", "chart"),        # Valid
        ("Chart Type", "3", "chart"),        # Invalid
        ("Time Series", "4", "series"),      # Valid
        ("Time Series", "5", "series"),      # Invalid
        ("Start Date", "2023-10-01", "date"),# Valid
        ("End Date", "10-01-2023", "date"),  # Invalid
    ]
    
    passed_count = 0
    for label, val, c_type in test_cases:
        if validate(label, val, c_type):
            passed_count += 1
            
    print(f"Tests ran: {passed_count}/{len(test_cases)} Passed")

if __name__ == "__main__":
    run_unit_tests()