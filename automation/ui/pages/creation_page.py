"""Candidate creation controls verified only against offline fixtures."""
from urllib.parse import urljoin

from playwright.sync_api import expect

from ui.components.dashboard_menus import DashboardMenus
from ui.pages.base_page import BasePage


class CreationPage(BasePage):
    def button(self, name):
        return self.page.get_by_role("button", name=name, exact=True)

    def verify_first_subject(self, available):
        first = self.button("Create First Subject")
        message = self.page.get_by_text("No subjects yet", exact=True)
        for control in (first, message):
            if available:
                expect(control).to_be_visible()
            else:
                expect(control).to_be_hidden()
        expect(self.button("New Subject")).to_be_visible()

    def start_subject(self, entry):
        if entry == "Main menu > Subjects":
            DashboardMenus(self.page).open_subjects()
            expect(self.page.get_by_role("heading", name="Subjects", exact=True)).to_be_visible()
            entry = "New Subject"
        form_url = urljoin(self.page.url, "/teacher/subjects/new")
        self.button(entry).click()
        expect(self.page).to_have_url(form_url)
        expect(self.page.get_by_role("heading", name="Create New Subject", exact=True)).to_be_visible()
        expect(self.button("Cancel")).to_be_visible()

    def save_subject(self, name, description, topics, return_url):
        self.page.get_by_label("Subject Name", exact=True).fill(name)
        self.page.get_by_label("Description", exact=True).fill(description)
        self.page.get_by_label("Sections / Topics (one per line)", exact=True).fill("\n".join(topics))
        with self.page.expect_navigation(url=return_url):
            self.button("Save Subject").click()

    def save_batch(self, name, return_url):
        self.page.get_by_label("Batch name", exact=True).fill(name)
        with self.page.expect_navigation(url=return_url):
            self.button("Save").click()

    def verify_saved(self, url, academy, collection, name):
        self.page.reload()
        expect(self.page).to_have_url(url)
        expect(self.page.get_by_role("banner")).to_have_text(academy)
        listing = self.page.get_by_role("list", name=collection, exact=True)
        item = listing.get_by_text(name, exact=True)
        expect(item).to_have_count(1)
        expect(item).to_be_visible()

    def verify_subject_form(self):
        expect(self.page.get_by_role("heading", name="Create New Subject", exact=True)).to_be_visible()
        for label in ("Subject Name", "Description", "Sections / Topics (one per line)"):
            field = self.page.get_by_label(label, exact=True)
            expect(field).to_be_visible()
            expect(field).to_be_editable()
        expect(self.button("Save Subject")).to_be_visible()
        expect(self.button("Save Subject")).to_be_enabled()

    def verify_batch_page(self):
        expect(self.page.get_by_role("heading", name="Batch Management", exact=True)).to_be_visible()
        expect(self.button("New Batch")).to_be_visible()
        expect(self.button("New Batch")).to_be_enabled()

    def fill_subject_draft(self, name, description, topics):
        self.verify_subject_form()
        for label, value in (("Subject Name", name), ("Description", description),
                             ("Sections / Topics (one per line)", "\n".join(topics))):
            self.page.get_by_label(label, exact=True).fill(value)

    def verify_subject_draft(self, origin, name, description, topics):
        expect(self.page).to_have_url(origin + "/teacher/subjects/new")
        save = self.button("Save Subject")
        assert save.evaluate("""button => {
            const form = button.form;
            return !!form && button.type === 'submit' &&
                (button.getAttribute('formmethod') || form.method).toLowerCase() === 'post' &&
                (button.hasAttribute('formaction') ? button.formAction : form.action) === location.href;
        }""")
        for label, value in (("Subject Name", name), ("Description", description),
                             ("Sections / Topics (one per line)", "\n".join(topics))):
            field = self.page.get_by_label(label, exact=True)
            expect(field).to_have_value(value)
            assert field.evaluate("(field, button) => field.form === button.form && !!field.name",
                                  save.element_handle())

    def verify_batch_form(self, origin):
        self.verify_batch_page()
        # A closed dialog can contain the form. Do not open it or read existing records.
        forms = self.page.locator("form").evaluate_all("""(forms, target) => forms
            .filter(form => form.method === 'post' && form.action === target)
            .map(form => Array.from(form.elements).filter(el =>
                el.tagName === 'INPUT' && el.type === 'text' &&
                ['name', 'batch_name'].includes(el.name) && !el.disabled && !el.readOnly
            ).length)""", origin + "/teacher/batches/new")
        assert forms == [1], "Expected one batch creation form with one name input"
