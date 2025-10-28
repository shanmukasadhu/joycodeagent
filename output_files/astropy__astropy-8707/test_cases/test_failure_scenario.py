import sys


def test_header_and_card_fromstring_accept_bytes():
    """
    Reproduce the reported bug: Header.fromstring and Card.fromstring do not
    accept Python 3 bytes.

    This test must fail on the original code (where bytes are not supported)
    and pass after the fix (where both unicode str and bytes are accepted).
    """

    # Ensure we import the repository-under-test
    if '/testbed' not in sys.path:
        sys.path.insert(0, '/testbed')

    from astropy.io.fits import Header, Card

    # Build a minimal valid FITS header string
    hdr = Header([Card('SIMPLE', True), Card('BITPIX', 8)])
    header_str = hdr.tostring(endcard=True, padding=False)
    header_bytes = header_str.encode('ascii')

    print('Constructed header string (len={}):'.format(len(header_str)))
    print(header_str)

    # The bug: this call should accept bytes; on the buggy version it raises
    # an exception during parsing because of str/bytes mixing
    hdr_from_bytes = Header.fromstring(header_bytes)
    assert hdr_from_bytes['SIMPLE'] is True, 'Expected SIMPLE to be True'
    assert hdr_from_bytes['BITPIX'] == 8, 'Expected BITPIX to be 8'

    # Similarly for Card.fromstring: it should accept a bytes image
    card_img_str = Card('TESTKEY', 42).image
    card_img_bytes = card_img_str.encode('ascii')
    card_from_bytes = Card.fromstring(card_img_bytes)
    # Accessing keyword/value forces parsing of the image
    assert card_from_bytes.keyword == 'TESTKEY'
    assert card_from_bytes.value == 42

    print('PASS: Header.fromstring/Card.fromstring accept bytes and parsed correctly')
