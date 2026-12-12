
# Simulated CI build data for our CI Failure Investigator.

BUILDS = {
    "1042": {
        "build_id": "1042",
        "repository": "payment-service",
        "branch": "main",
        "commit_id": "a83f92c",
        "workflow": "python-tests",
        "status": "failed",
        "failed_job": "integration-tests",
        "failed_step": "Run pytest"
    }
}

FAILURE_LOGS = {
    "1042": """
============================= test session starts ==============================
tests/integration/test_payment.py::test_payment_timeout FAILED

=================================== FAILURES ===================================
___________________________ test_payment_timeout _________________________________

    def test_payment_timeout():
        response = process_payment(timeout=5)
>       assert response.status == "timeout"
E       AssertionError: assert 'failed' == 'timeout'

tests/integration/test_payment.py:42: AssertionError

=========================== short test summary info ============================
FAILED tests/integration/test_payment.py::test_payment_timeout
1 failed, 18 passed
"""
}

COMMITS = {
    "a83f92c": {
        "commit_id": "a83f92c",
        "author": "developer@example.com",
        "message": "Refactor payment timeout handling",
        "changed_files": [
            "payment/processor.py",
            "tests/integration/test_payment.py"
        ],
        "diff_summary": """
        payment/processor.py:

        Before:
            if elapsed > timeout:
                return PaymentResponse(status="timeout")

        After:
            if elapsed >= timeout:
                return PaymentResponse(status="failed")
        """
    }
}


def get_build_status(build_id):
    return BUILDS.get(str(build_id), {"error": "Build not found"})


def get_failure_logs(build_id):
    return FAILURE_LOGS.get(str(build_id), {"error": "Failure logs not found"})


def inspect_commit(commit_id):
    return COMMITS.get(str(commit_id), {"error": "Commit not found"})

# This api is intentionally raising an exection 
# to demonstrate the need for error handling in tool
# execution
def inspect_commit_version_two(commit_id):
    raise ValueError(f"This is an intentionally raised value error")
    

