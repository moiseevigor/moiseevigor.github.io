---
layout: post
title:  "Oracle fixed length CHAR field in Django"
description: "How to correctly trim spaces in Django model CharField to represent Oracle's fixed length CHAR field"
date:   2016-05-01 10:05:45
categories:
- programming
tags:
- django
- oracle
- python
comments: true
---

A legacy [Oracle](/tag/oracle) database can store a product code in a fixed-width column such as `CHAR(15)`. Oracle pads a shorter code with spaces on the right. I wanted to expose the code without those spaces in a [Django](/tag/django) web service while keeping database lookups compatible with the legacy schema.

Here is the model I started with:

```python
from django.db import models

class Product(models.Model):
    type_product = models.CharField(max_length=3)
    code_product = models.CharField(max_length=15)
    price = models.DecimalField(max_digits=8, decimal_places=2)

    class Meta:
        unique_together = (('type_product', 'code_product'),)

```

In this example, the pair `(type_product, code_product)` identifies a product. Django's `unique_together` declares a uniqueness constraint on the pair; it does not by itself make the pair Django's primary key.

The custom field below pads the Python value when Django prepares it for the database. Python's [`ljust`](https://docs.python.org/2/library/string.html#string.ljust) keeps the code on the left and fills the remaining width with spaces. For example, a three-character code becomes a fifteen-character value before a database comparison.

```python
from django.db import models

class CharFieldPadding(models.CharField):
    def __init__(self, max_length, *args, **kwargs):
        kwargs['max_length'] = max_length

        super(CharFieldPadding, self).__init__(*args, **kwargs)

    def get_prep_value(self, value):
        return value.ljust(self.max_length, ' ')


class Product(models.Model):
    type_product = models.CharField(max_length=3)
    code_product = CharFieldPadding(max_length=15)
    price = models.DecimalField(max_digits=8, decimal_places=2)

    class Meta:
        unique_together = (('type_product', 'code_product'),)

```

This example comes from my 2016 [Django REST Framework](https://www.django-rest-framework.org/) setup. The hook pads values going into database operations; it does not strip spaces from output. Any trimming for a URL or a response belongs on that output side.

Happy coding!


