# Automated tests for Task 04
from refactored_code import get_status

assert get_status(50) == "Pass"
assert get_status(49) == "Fail"
assert get_status(100) == "Pass"
assert get_status(0) == "Fail"

print("All tests passed!")
