"""
Checks that a lowercase model name in a string ForeignKey reference resolves.

Django matches model names case-insensitively, so `auth.user` refers to `User`
and a bare `chapter` refers to `Chapter`. Both forms have to infer the target
model, or every attribute reached through the key is reported missing.
https://github.com/pylint-dev/pylint-django/issues/456
"""

# pylint: disable=missing-docstring, hard-coded-auth-user
from django.db import models


class Chapter(models.Model):
    title = models.CharField(max_length=20)

    def shout(self):
        return self.title.upper()


class LowercaseAppLabelRef(models.Model):
    user = models.ForeignKey("auth.user", models.PROTECT)

    def probe(self):
        return self.user.get_username()


class LowercaseBareRef(models.Model):
    chapter = models.ForeignKey("chapter", models.CASCADE)

    def probe(self):
        return self.chapter.shout()
