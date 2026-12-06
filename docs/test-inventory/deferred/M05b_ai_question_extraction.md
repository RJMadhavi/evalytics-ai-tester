---
module: M05b
feature: AI Question Extraction from PDF/DOCX
scope: deferred
inventory_status: Deferred by project scope decision
priority: P1 (from module register)
---

# M05b — AI Question Extraction from PDF/DOCX

## Scope status

**Deferred.** This is the only deferred feature in the current master test inventory. The project owner has confirmed that Equation Converter (M07), Genie (M13) and AI Translation (M14) are in scope. M06 explanations are also in scope under ADR-0004.

## Functionality description

The prior module register and test plan describe upload of PDF/DOCX documents and AI extraction of multiple-choice questions, options, answer keys and potentially associated diagrams, tables or formulas. This description is based on earlier project documentation and must be revalidated if the feature is brought back into scope.

## Why it is retained in the inventory

- Makes the deferred feature visible rather than silently omitting it.
- Prevents deferred coverage from being reported as passed.
- Preserves a place to add test cases if scope changes.
- Separates extraction testing from manual question entry (M05a).

## Future test areas — not active test cases

If the feature is re-enabled, consider:
- Supported PDF/DOCX formats and size limits.
- Text-based, scanned, multi-column and image-heavy documents.
- Question/option/answer-key extraction precision and recall.
- Diagram, table, formula and question association.
- Duplicate and malformed content.
- Unsupported/corrupted files and error recovery.
- Processing time, quota consumption and cost.
- Review/edit workflow before extracted questions enter the question bank.
- Privacy, malware scanning and tenant isolation for uploaded files.

No test execution or AI quota use is authorized by this deferred register.
