"""Test the ignored-checks-for-useless-suppression option."""
# pylint: enable=useless-suppression

APPLE = 1  # pylint: disable=unused-variable
BANANA = 2  # pylint: disable=no-member
CHERRY = 3  # pylint: disable=unused-argument  # [useless-suppression]
DATE = 4  # pylint: disable=deprecated-method  # [useless-suppression]
FIG = 5  # pylint: disable=cyclic-import
GRAPE = 6  # pylint: disable=duplicate-code


def pick():
    """An ignored check is still disabled when there is something to disable."""
    pear = 7  # pylint: disable=unused-variable
