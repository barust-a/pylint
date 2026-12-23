"""Test the default value of the ignored-checks-for-useless-suppression option."""
# pylint: enable=useless-suppression

APPLE = 1  # pylint: disable=deprecated-argument
BANANA = 2  # pylint: disable=deprecated-class
CHERRY = 3  # pylint: disable=deprecated-decorator
DATE = 4  # pylint: disable=deprecated-method
FIG = 5  # pylint: disable=deprecated-module
GRAPE = 6  # pylint: disable=cyclic-import
LEMON = 7  # pylint: disable=duplicate-code
MANGO = 8  # pylint: disable=unused-variable  # [useless-suppression]
