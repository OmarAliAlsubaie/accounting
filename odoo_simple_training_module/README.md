# Simple Training Module for Odoo 17

This is a tiny example Odoo 17 module meant for training and interview demos.

Features:
- Model: training.course (title, code, instructor, attendees, dates, seats, state)
- Views: list and form with simple buttons
- Security: basic access rule for users

How to use:
1. Copy the `odoo_simple_training_module` folder into your Odoo addons path.
2. Restart Odoo server.
3. Update apps list in Odoo and install "Simple Training Module".
4. Go to Training -> Courses to create and manage courses.

Files:
- models/training_course.py: business model and actions
- views/*.xml: views and menus
- security/ir.model.access.csv: simple access rights
- __manifest__.py: module descriptor

Notes for interviews:
- Discuss model design, fields and relations
- Talk about constraints and simple business methods
- Explain Odoo view architecture, actions, and menus
