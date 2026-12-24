"""What the pdfcraft tools do, from https://github.com/storytold/pdfcraft/tree/v0.18.2."""

from .review import AppReview

REVIEWS = {
    "pdfcraft_bookmark_add": AppReview(
        "destructive", "bookmark_add", "document", "adds a bookmark"
    ),
    "pdfcraft_bookmark_list": AppReview(
        "read", "bookmark_list", "open document", "nothing; the app marks it read-only"
    ),
    "pdfcraft_bookmark_set_page": AppReview(
        "destructive",
        "bookmark_set_page",
        "document",
        "changes the target of a bookmark",
    ),
    "pdfcraft_command_list": AppReview(
        "read", "command_list", "app catalog", "nothing; the app marks it read-only"
    ),
    "pdfcraft_command_run": AppReview(
        "destructive", "command_run", "any command", "runs any command that has a tool"
    ),
    "pdfcraft_doc_audit_redactions": AppReview(
        "read",
        "doc_audit_redactions",
        "open document",
        "nothing; the app marks it read-only",
    ),
    "pdfcraft_doc_export_text": AppReview(
        "destructive", "doc_export_text", "write root", "writes a text file"
    ),
    "pdfcraft_doc_inspect": AppReview(
        "read", "doc_inspect", "open document", "nothing; the app marks it read-only"
    ),
    "pdfcraft_form_detect_fields": AppReview(
        "destructive",
        "form_detect_fields",
        "document",
        "adds form fields to the document",
    ),
    "pdfcraft_form_fields": AppReview(
        "read", "form_fields", "open document", "nothing; the app marks it read-only"
    ),
    "pdfcraft_form_fill": AppReview(
        "destructive", "form_fill", "document", "changes the values of form fields"
    ),
    "pdfcraft_ocr_recognize": AppReview(
        "destructive", "ocr_recognize", "document", "adds recognized text to pages"
    ),
    "pdfcraft_ocr_status": AppReview(
        "read", "ocr_status", "app catalog", "nothing; the app marks it read-only"
    ),
    "pdfcraft_page_extract": AppReview(
        "destructive",
        "page_extract",
        "document, write root",
        "makes a new PDF, open or as a file",
    ),
    "pdfcraft_redact_apply": AppReview(
        "destructive", "redact_apply", "document", "removes the marked content for good"
    ),
    "pdfcraft_redact_mark": AppReview(
        "destructive", "redact_mark", "document", "adds redaction marks"
    ),
    "pdfcraft_text_extract": AppReview(
        "read", "text_extract", "open document", "nothing; the app marks it read-only"
    ),
}
