from typing import Optional

from django.contrib.admin import StackedInline, TabularInline
from django.contrib.admin.views.main import ChangeList
from django.contrib.contenttypes.admin import GenericTabularInline
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator
from django.db.models import QuerySet
from django.http import HttpRequest


class InlineChangeList:
    """
    Used by template to construct the paginator
    """

    can_show_all = True
    multi_page = True
    get_query_string = ChangeList.__dict__['get_query_string']

    def __init__(self, request: HttpRequest, page_num: int, paginator: Paginator):
        self.show_all = 'all' in request.GET
        self.page_num = page_num
        self.paginator = paginator
        self.result_count = paginator.count
        self.params = dict(request.GET.items())


class PaginationFormSetBase:
    queryset: Optional[QuerySet] = None
    request: Optional[HttpRequest] = None
    per_page = 20
    pagination_key = 'page'
    htmx_enabled = True

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.mount_paginator()
        self.mount_queryset()

    def get_page_num(self) -> int:
        assert self.request is not None
        page = self.request.GET.get(self.pagination_key)
        if page and page.isnumeric() and page > '0':
            return int(page)
        page = self.request.POST.get(f"_paginator-plus-{self.prefix}")
        if page and page.isnumeric() and page > '0':
            return int(page)

        return 1

    def get_page(self, paginator: Paginator, page: int):
        if page <= paginator.num_pages:
            return paginator.page(page)

        return paginator.page(1)

    def mount_paginator(self, page_num: int = None):
        assert self.queryset is not None and self.request is not None

        page_num = self.get_page_num() if not page_num else page_num
        self.paginator = Paginator(self.queryset, self.per_page)
        self.page = self.get_page(self.paginator, page_num)
        self.cl = InlineChangeList(self.request, page_num, self.paginator)

    def get_submitted_pks(self) -> list:
        pk_field = self.model._meta.pk
        to_python = self._get_to_python(pk_field)
        pks = []
        for i in range(min(self.initial_form_count(), self.total_form_count())):
            try:
                pk = to_python(self.data.get(f'{self.add_prefix(i)}-{pk_field.name}'))
            except ValidationError:
                continue
            if pk is not None:
                pks.append(pk)
        return pks

    def mount_queryset(self):
        if self.is_bound:
            # Objects could have moved to another page since the form was rendered,
            # so look for the submitted ones instead of the current page.
            self._queryset = self.queryset.filter(pk__in=self.get_submitted_pks())
            return

        if self.cl.show_all:
            self._queryset = self.queryset

        self._queryset = self.page.object_list


class InlinePaginated:
    pagination_key = 'page'
    template = 'admin/tabular_paginated.html'
    per_page = 20
    extra = 0
    htmx_enabled = True

    def get_formset(self, request, obj=None, **kwargs):
        formset_class = super().get_formset(request, obj, **kwargs)

        class PaginationFormSet(PaginationFormSetBase, formset_class):
            pagination_key = self.pagination_key

        PaginationFormSet.request = request
        PaginationFormSet.per_page = self.per_page
        PaginationFormSet.htmx_enabled = self.htmx_enabled
        return PaginationFormSet


class StackedInlinePaginated(InlinePaginated, StackedInline):
    template = 'admin/stacked_paginated.html'


class TabularInlinePaginated(InlinePaginated, TabularInline):
    pass


class GenericTabularInlinePaginated(InlinePaginated, GenericTabularInline):
    pass
