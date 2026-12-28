"""Fixed selections. Never accept raw pytest selectors or URLs from dispatch."""
LOGIN = "live/test_login.py::test_owner_login"
SUBJECT = "live/test_login.py::test_subject_form"
BATCH = "live/test_login.py::test_batch_page"
OWNER = "live/test_login.py::test_owner_links"
DRAFT = "live/test_login.py::test_subject_draft"
BATCH_FORM = "live/test_login.py::test_batch_form"
CHECKS = {
    LOGIN: ("EVA-TC0101", "Login and dashboard landing"),
    SUBJECT: ("EVA-TC1801", "New subject form only"),
    BATCH: ("EVA-TC0307", "Batch management page only"),
    OWNER: ("EVA-TC0201", "Owner navigation links only"),
    DRAFT: ("EVA-TC1801", "Subject draft without save"),
    BATCH_FORM: ("EVA-TC0307", "Batch form markup only"),
}
SUITES = {
    "Login": (LOGIN,),
    "Subjects": (LOGIN, SUBJECT),
    "Batches": (LOGIN, BATCH),
    "ReadOnly": (LOGIN, SUBJECT, BATCH),
    "OwnerFlows": (LOGIN, OWNER, DRAFT, BATCH_FORM),
}
