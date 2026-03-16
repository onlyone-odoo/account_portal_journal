===============================
Portal Invoice Journal Filter
===============================

.. |badge1| image:: https://img.shields.io/badge/maturity-Stable-brightgreen
    :target: https://odoo-community.org/page/development-status
    :alt: Stable
.. |badge2| image:: https://img.shields.io/badge/licence-LGPL--3-blue.png
    :target: http://www.gnu.org/licenses/lgpl-3.0-standalone.html
    :alt: License: LGPL-3

.. |badge3| image:: https://onlyone.odoo.com/web/image/website/1/logo/OnlyOne%20Soft?unique=dccda5b
    :target: https://onlyone.odoo.com/
    :alt: OnlyOne


|badge1| |badge2| |badge3|

This module extends the **customer portal** so you can restrict which **invoices and bills** portal users see on `/my/invoices`. You can choose one or more **journals** per **website**; only moves from those journals are listed. If no journals are selected, behaviour is unchanged (all invoices visible, as in standard Odoo).

**Table of contents**

.. contents::
   :local:

Install
=======

* Install the **account** and **website** modules if not already installed.
* Install this module from the Odoo Apps menu or by adding the addons path and updating the app list.

Configure
=========

1. Go to **Website** (or **Settings** if you use the website settings menu).
2. Open **Configuration** → **Websites** and open the website you want to configure.
3. Open the **Portal Invoices** tab.
4. In **Allowed Journals**, select the journal(s) whose invoices and bills should be visible in the customer portal for this website. Leave empty to show all (default).
5. Save.

Usage
=====

* Portal users (customers/vendors) who go to **My Account** → **Your Invoices** / **Our Invoices** or directly to `/my/invoices` will only see invoices and bills from the journals you configured for the current website.
* The counters on the portal home and the list on `/my/invoices` (including filters and pager) respect this restriction.
* With **multi-website**, each website can have its own set of allowed journals.

Known issues / Roadmap
======================

* None at this time.

Bug Tracker
===========

* For issues and feature requests, contact the maintainers or use your usual support channel.

Credits
=======

Authors
~~~~~~~

* Be OnlyOne

Contributors
~~~~~~~~~~~~

* `Be OnlyOne <https://onlyone.odoo.com/>`_

  * Matías Bressanello

Maintainers
~~~~~~~~~~~

This module is maintained by Be OnlyOne.
