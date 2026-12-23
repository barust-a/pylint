Add the ``ignored-checks-for-useless-suppression`` option, to list the messages for which
``useless-suppression`` is never emitted. An empty value makes ``useless-suppression``
check the ``deprecated-*`` messages too, which are ignored by default.

Closes #8670
Refs #5898
