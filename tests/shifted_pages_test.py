import unittest

from django.contrib.admin import site
from django.db import connection
from django.test import RequestFactory

from django_admin_inline_paginator_plus.admin import TabularInlinePaginated

from .models import Child, Parent


class ChildInline(TabularInlinePaginated):
    model = Child
    fields = ('name',)
    ordering = ('pk',)
    per_page = 2

    def has_view_or_change_permission(self, request, obj=None):
        return True

    has_add_permission = has_change_permission = has_delete_permission = has_view_or_change_permission


class TestSaveAfterPagesShifted(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with connection.schema_editor() as editor:
            editor.create_model(Parent)
            editor.create_model(Child)

    @classmethod
    def tearDownClass(cls):
        with connection.schema_editor() as editor:
            editor.delete_model(Child)
            editor.delete_model(Parent)

    def setUp(self):
        self.parent = Parent.objects.create(name='parent')
        self.children = [Child.objects.create(parent=self.parent, name=f'child{i}') for i in range(6)]
        self.addCleanup(self.parent.delete)

    def submit(self, pks, **extra):
        """Submit the second page containing given objects."""
        data = {'child_set-TOTAL_FORMS': len(pks), 'child_set-INITIAL_FORMS': len(pks)}
        for i, pk in enumerate(pks):
            data.update(
                {
                    f'child_set-{i}-id': pk,
                    f'child_set-{i}-parent': self.parent.pk,
                    f'child_set-{i}-name': f'child{i + 2}',
                }
            )
        data.update(extra)
        request = RequestFactory().post('/?page=2', data)
        inline = ChildInline(Parent, site)
        formset_class = inline.get_formset(request, self.parent)
        return formset_class(request.POST, instance=self.parent, queryset=inline.get_queryset(request))

    def names(self):
        return list(Child.objects.order_by('pk').values_list('name', flat=True))

    def test_delete_and_edit_after_pages_shifted(self):
        pks = [child.pk for child in self.children[2:4]]
        self.children[0].delete()
        self.children[1].delete()

        formset = self.submit(pks, **{'child_set-0-DELETE': 'on', 'child_set-1-name': 'renamed'})
        self.assertTrue(formset.is_valid(), formset.errors)
        formset.save()

        self.assertEqual(self.names(), ['renamed', 'child4', 'child5'])

    def test_only_submitted_objects_are_loaded(self):
        pks = [child.pk for child in self.children[2:4]]
        self.assertEqual([child.pk for child in self.submit(pks).get_queryset()], pks)

    def test_invalid_pk_is_rejected(self):
        formset = self.submit(['abc', self.children[3].pk])
        self.assertFalse(formset.is_valid())
        self.assertEqual(len(self.names()), 6)
