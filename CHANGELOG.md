# Change Log
All notable changes to this project will be documented in this file.


## [0.1.6] - 25-12-2026

   * ### Changed
     - Serve `htmx` from static files instead of CDN. Run `collectstatic` after upgrading. More details in [pr #21](https://github.com/DmytroLitvinov/django-admin-inline-paginator-plus/pull/21)
     - Reload the page on browser "Back" after changing pages, so inlines keep working
   * ### Fixed
     - Reinitialize inline after changing pages: "Add another" link, autocomplete, date pickers, `filter_horizontal` and prepopulated fields. More details in [pr #18](https://github.com/DmytroLitvinov/django-admin-inline-paginator-plus/pull/18) and [issue #11](https://github.com/DmytroLitvinov/django-admin-inline-paginator-plus/issues/11)
     - Keep collapsible inline expanded when changing pages (Django 5.1+). More details in [pr #19](https://github.com/DmytroLitvinov/django-admin-inline-paginator-plus/pull/19) and [issue #13](https://github.com/DmytroLitvinov/django-admin-inline-paginator-plus/issues/13)
     - Save and delete submitted objects even if they moved to another page after the form was opened. More details in [pr #20](https://github.com/DmytroLitvinov/django-admin-inline-paginator-plus/pull/20)
     - Fix wrong link to the last page. More details in [pr #16](https://github.com/DmytroLitvinov/django-admin-inline-paginator-plus/pull/16) and [issue #15](https://github.com/DmytroLitvinov/django-admin-inline-paginator-plus/issues/15)
   * ### Credits
     - Thanks to @A-Shevchenko and @hgbao for this release 👍

## [0.1.5] - 06-03-2026

   * ### Added
     - Add `htmx_enabled` option to turn off loading of `htmx`. More details in [pr #12](https://github.com/DmytroLitvinov/django-admin-inline-paginator-plus/pull/12)
   * ### Changed
     - Improve CSS for light and dark modes. More details in [pr #14](https://github.com/DmytroLitvinov/django-admin-inline-paginator-plus/pull/14)
   * ### Credits
     - Thanks to @liambuchanan and @hgbao for this release 👍

## [0.1.4] - 27-03-2025

    * ### Changed
     - Nothing new - just improve README and CHANGELOG's link and tested versions for PyPI package

## [0.1.3] - 22-02-2025

   * ### Fixed
     - Fix URL params in htmx, restore no JS support. More details in [pr #4](https://github.com/DmytroLitvinov/django-admin-inline-paginator-plus/pull/4)
     - Thanks to @pmdevita for these recent releases 👍

## [0.1.2] - 22-02-2025

   * ### Fixed
     - Fix deleting an item from a subsequent page of TabularInlinePaginated when GET params are presented. More details in [issue #3](https://github.com/DmytroLitvinov/django-admin-inline-paginator-plus/issues/3)

## [0.1.1] - 26-07-2024

   * ### Added
     - Add classifiers for Django versions
   * ### Changed
     - Change Development status from Beta to Production/Stable

## [0.1.0] - 10-07-2024

New forked version `django-admin-inline-paginator-plus` 🎉

   * ### Added
     - Add StackedInlinePaginated
     - Add `htmx` for AJAX-paginated support
   * ### Changed
   * ### Fixed
   * ### Credits
     - Thanks to @jazzband for the original `django-admin-inline-paginator` project
