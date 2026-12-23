#
# Copyright (c) 2016 - 2024 -- Lars Heuer
# All rights reserved.
#
# License: BSD License
#
"""\
Tests against Kanji encoding.
"""
import pytest
import segno
from segno import consts, encoder


def test_detect_kanji():
    qr = segno.make('続きを読む')
    assert 'kanji' == qr.mode
    assert qr.is_micro
    assert 'M3-L' == qr.designator


def test_detect_kanji_encoder():
    qr = encoder.encode('続きを読む')
    assert 1 == len(qr.segments)
    segment = qr.segments[0]
    assert consts.MODE_KANJI == segment.mode
    assert 5 == segment.char_count


def test_detect_kanji_encoder2():
    qr = encoder.encode('漢字')
    assert 1 == len(qr.segments)
    segment = qr.segments[0]
    assert consts.MODE_KANJI == segment.mode
    assert 2 == segment.char_count


def test_kanji_bytes():
    qr = encoder.encode('続きを読む'.encode(consts.KANJI_ENCODING))
    assert 1 == len(qr.segments)
    segment = qr.segments[0]
    assert consts.MODE_KANJI == segment.mode
    assert 5 == segment.char_count


def test_encode_kanji_byte():
    qr = encoder.encode('漢字'.encode(consts.KANJI_ENCODING))
    assert 1 == len(qr.segments)
    segment = qr.segments[0]
    assert consts.MODE_KANJI == segment.mode
    assert 2 == segment.char_count


def test_encode_kanji_byte2():
    qr = encoder.encode('漢字'.encode(consts.KANJI_ENCODING),
                        encoding=consts.KANJI_ENCODING)
    assert 1 == len(qr.segments)
    segment = qr.segments[0]
    assert consts.MODE_KANJI == segment.mode
    assert 2 == segment.char_count


@pytest.mark.parametrize('data, encoding', [('ça', None),
                                            ('épée', None),
                                            ('ça', 'latin1'),
                                            ('かな', 'utf-8')])
def test_other_encoding_is_not_kanji(data, encoding):
    # The bytes are in the range of Shift_JIS, but mean something else there
    qr = segno.make(data, encoding=encoding)
    assert 'byte' == qr.mode


@pytest.mark.parametrize('encoding', [None, 'shift_jis', 'Shift-JIS', 'sjis', 'cp932'])
def test_kanji_encodings(encoding):
    qr = segno.make('漢字', encoding=encoding)
    assert 'kanji' == qr.mode


if __name__ == '__main__':
    pytest.main([__file__])
