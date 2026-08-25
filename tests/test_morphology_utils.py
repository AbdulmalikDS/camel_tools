# -*- coding: utf-8 -*-
# MIT License
#
# Copyright 2018-2026 New York University Abu Dhabi
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""Tests for camel_tools.morphology.utils."""

from types import SimpleNamespace

from camel_tools.morphology.utils import merge_features


class TestMergeFeatures(object):

    def test_source_not_overwritten_by_affix(self):
        # Issue #139: affix source (always 'lex') must not clobber stem source
        db = SimpleNamespace(defines={}, compute_feats=set())
        stem = {'diac': u'كتاب', 'source': 'wiki', 'pos': 'noun'}
        suffix = {'diac': u'', 'source': 'lex', 'pos': '-'}
        result = merge_features(db, {}, stem, suffix)
        assert result['source'] == 'wiki'
        assert result['pos'] == 'noun'
