"""Candidate English editor controls. Never submit the form."""
import re

from playwright.sync_api import expect

from ui.pages.base_page import BasePage


class QuestionEditor(BasePage):
    subject = "QA_Automation"
    section = "QA_Practice"
    prompt = "QA_What is 3 + 4?"
    options = {"A": "5", "B": "6", "C": "7", "D": "8"}
    correct = "C"

    def editor_path(self, origin):
        link = self.page.get_by_role("link", name=self.subject, exact=True)
        expect(link).to_have_count(1)
        expect(link).to_be_visible()
        target = link.evaluate("a => a.href")
        match = re.fullmatch(re.escape(origin) + r"(/teacher/subjects/[1-9][0-9]*/questions)", target)
        if not match:
            raise ValueError("Unexpected synthetic subject destination")
        return match.group(1) + "/new"

    def field(self, label):
        if label in ("Difficulty", "Section"):
            return self.page.get_by_role("combobox", name=label, exact=True)
        return self.page.get_by_label(label, exact=True)

    def fill(self):
        self.field("Question").fill(self.prompt)
        for key, value in self.options.items():
            self.field(f"Option {key}").fill(value)

    def verify_draft(self):
        expect(self.field("Question")).to_have_value(self.prompt)
        for key, value in self.options.items():
            expect(self.field(f"Option {key}")).to_have_value(value)

    def answer(self, key):
        return self.page.get_by_role("radio", name=f"Correct answer {key}", exact=True)

    def choose_correct(self):
        self.answer("A").check()
        expect(self.answer("A")).to_be_checked()
        self.answer(self.correct).check()

    def verify_answer(self):
        for key in self.options:
            expect(self.answer(key)).to_be_checked(checked=key == self.correct)
        self.verify_draft()

    def choose_metadata(self):
        difficulty = self.field("Difficulty")
        for value in ("E", "M", "H"):
            difficulty.select_option(value=value)
            expect(difficulty).to_have_value(value)
        self.field("Section").select_option(label=self.section)

    def verify_metadata(self):
        expect(self.field("Difficulty")).to_have_value("H")
        expect(self.field("Section").locator("option:checked")).to_have_text(self.section)
        self.verify_answer()
