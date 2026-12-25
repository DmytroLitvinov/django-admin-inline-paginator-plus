import unittest
from types import SimpleNamespace

from django.template.loader import render_to_string


class TestKeepExpandedInline(unittest.TestCase):
    def render(self, htmx_enabled=True):
        formset = SimpleNamespace(prefix='state_set', pagination_key='state_page', htmx_enabled=htmx_enabled)
        return render_to_string('admin/paginated_base.html', {'inline_admin_formset': SimpleNamespace(formset=formset)})

    def test_expanded_state_is_kept_on_page_change(self):
        html = self.render()
        self.assertIn('const wrapperId = "state_set-group-wrapper-js"', html)
        self.assertIn("addEventListener('htmx:beforeSwap'", html)

    def test_collapsible_fieldsets_of_rows_are_not_matched(self):
        html = self.render()
        self.assertIn('> .inline-group > fieldset > details', html)
        self.assertNotIn('} fieldset > details', html)

    def test_expanded_on_load_when_page_is_in_url(self):
        self.assertIn('.has("state_page")', self.render(htmx_enabled=False))
