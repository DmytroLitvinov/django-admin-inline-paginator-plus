import unittest
from types import SimpleNamespace

from django.contrib.staticfiles.finders import find
from django.template.loader import render_to_string


class TestBundledHtmx(unittest.TestCase):
    def render(self, htmx_enabled=True):
        formset = SimpleNamespace(prefix='state_set', pagination_key='state_page', htmx_enabled=htmx_enabled)
        return render_to_string('admin/paginated_base.html', {'inline_admin_formset': SimpleNamespace(formset=formset)})

    def test_htmx_is_served_from_static_files(self):
        html = self.render()
        self.assertIn('django_admin_inline_paginator_plus/htmx.min.js', html)
        self.assertNotIn('https://', html)
        self.assertIsNotNone(find('django_admin_inline_paginator_plus/htmx.min.js'))

    def test_htmx_is_not_loaded_when_disabled(self):
        self.assertNotIn('htmx.min.js', self.render(htmx_enabled=False))
