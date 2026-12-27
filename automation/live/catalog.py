"""Fixed selections. Never accept raw pytest selectors or URLs from dispatch."""
LOGIN = "live/test_login.py::test_owner_login"
SUBJECT = "live/test_login.py::test_subject_form"
BATCH = "live/test_login.py::test_batch_page"
CHECKS = {
    LOGIN: ("EVA-TC0101", "Login and dashboard landing"),
    SUBJECT: ("EVA-TC1801", "New subject form only"),
    BATCH: ("EVA-TC0307", "Batch management page only"),
}
SUITES = {
    "Login": (LOGIN,),
    "Subjects": (LOGIN, SUBJECT),
    "Batches": (LOGIN, BATCH),
    "ReadOnly": (LOGIN, SUBJECT, BATCH),
}
