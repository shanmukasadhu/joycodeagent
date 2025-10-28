import sys


def test_header_and_card_fromstring_accept_str():
    """
    Happy path: Using unicode str inputs should work in both original and fixed code.
    Validates existing behavior remains intact.
    """

    if '/testbed' not in sys.path:
        sys.path.insert(0, '/testbed')

    from astropy.io.fits import Header, Card

    # Build a minimal valid FITS header string
    hdr = Header([Card('SIMPLE', True), Card('BITPIX', 8)])
    header_str = hdr.tostring(endcard=True, padding=False)

    print('Constructed unicode header string (len={}):'.format(len(header_str)))

    hdr_from_str = Header.fromstring(header_str)
    assert hdr_from_str['SIMPLE'] is True
    assert hdr_from_str['BITPIX'] == 8

    # Card.fromstring with unicode str image
    card_img_str = Card('TESTKEY', 42).image
    card_from_str = Card.fromstring(card_img_str)
    assert card_from_str.keyword == 'TESTKEY'
    assert card_from_str.value == 42

    print('PASS: Header.fromstring/Card.fromstring accept unicode str and parsed correctly')
