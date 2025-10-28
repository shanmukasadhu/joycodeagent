import sys


def test_header_fromstring_with_newline_separator():
    """
    Edge case: Use a newline separator between cards. This is close to the
    problematic area (string handling) but uses unicode str input, so it should
    pass on both original and fixed code.
    """
    if '/testbed' not in sys.path:
        sys.path.insert(0, '/testbed')

    from astropy.io.fits import Header, Card

    # Build a header and serialize with newlines between cards
    hdr = Header([Card('SIMPLE', True), Card('BITPIX', 8)])
    header_str_nl = hdr.tostring(sep='\n', endcard=True, padding=False)

    print('Constructed newline-separated header string (len={}):'.format(len(header_str_nl)))

    parsed = Header.fromstring(header_str_nl, sep='\n')
    assert parsed['SIMPLE'] is True
    assert parsed['BITPIX'] == 8

    print('PASS: Header.fromstring with newline separator parsed correctly')
