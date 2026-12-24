import unittest
from types import SimpleNamespace

from django.template.loader import render_to_string


class TestReinitInline(unittest.TestCase):
    def render(self, htmx_enabled=True):
        formset = SimpleNamespace(prefix='state_set', pagination_key='state_page', htmx_enabled=htmx_enabled)
        return render_to_string('admin/paginated_base.html', {'inline_admin_formset': SimpleNamespace(formset=formset)})

    def test_inline_is_reinitialized_after_page_change(self):
        html = self.render()
        self.assertIn("addEventListener('htmx:load'", html)
        self.assertIn('evt.target.id !== "state_set-group-wrapper-js"', html)
        self.assertIn('.stackedFormset(', html)
        self.assertIn('.tabularFormset(', html)
