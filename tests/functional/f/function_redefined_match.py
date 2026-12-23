"""Only one case of a match statement runs, so its cases don't redefine each other."""
# pylint: disable=missing-docstring, too-few-public-methods


def peel():
    return "peeled"


def one_definition_per_case(fruit):
    match fruit:
        case "banana":
            prepare = peel
        case "apple":
            def prepare():
                return "cored"
        case "cherry":
            def prepare():
                return "pitted"
        case _:
            class prepare:  # pylint: disable=invalid-name
                pass
    return prepare


class Basket:
    match peel():
        case "peeled":
            def weigh(self):
                return 1
        case _:
            def weigh(self):
                return 2


def nested_matches(fruit, size):
    match fruit:
        case "melon":
            match size:
                case "small":
                    def cut():
                        return 2
                case _:
                    def cut():
                        return 8
        case _:
            if size:
                def cut():
                    return 1
    return cut


def twice_in_one_case(fruit):
    match fruit:
        case "banana":
            prepare = peel
        case _:
            def prepare():
                return "washed"
            def prepare():  # [function-redefined]
                return "dried"
    return prepare


def twice_in_one_branch(fruit):
    if fruit == "banana":
        prepare = peel
    else:
        def prepare():
            return "washed"
        def prepare():  # [function-redefined]
            return "dried"
    return prepare


def before_and_after_the_match(fruit):
    prepare = peel
    match fruit:
        case "apple":
            def prepare():  # [function-redefined]
                return "cored"
    def prepare():  # [function-redefined]
        return "washed"
    return prepare


def in_two_matches(fruit, size):
    match fruit:
        case "apple":
            def prepare():
                return "cored"
    match size:
        case "small":
            def prepare():  # [function-redefined]
                return "washed"
    return prepare


def bound_by_a_pattern_whose_guard_failed(fruit):
    match fruit:
        case prepare if prepare is None:
            pass
        case _:
            def prepare():  # [function-redefined]
                return "washed"
    return prepare
