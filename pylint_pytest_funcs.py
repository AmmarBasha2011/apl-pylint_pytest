"""مولّد تلقائياً — مكتبة pylint_pytest لـ APL.

مكتبة pylint_pytest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylint_pytest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLINT_PYTEST_FUNCS = {
    "بيلينت_بيتيست_تشيكيرس_أساس_بيتيست_تشيكير": "pylint_pytest.checkers.BasePytestChecker",
    "بيلينت_بيتيست_تشيكيرس_أنواع_ريبلاسيمينت_أضف_ميساج": "pylint_pytest.checkers.types.replacement_add_message",
    "بيلينت_بيتيست_تشيكيرس_فيكستور_فيكستور_تشيكير": "pylint_pytest.checkers.fixture.FixtureChecker",
    "بيلينت_بيتيست_تشيكيرس_فيكستور_فيكستور_تشيكير_أغلق": "pylint_pytest.checkers.fixture.FixtureChecker.close",
    "بيلينت_بيتيست_تشيكيرس_فيكستور_فيكستور_تشيكير_افتح": "pylint_pytest.checkers.fixture.FixtureChecker.open",
    "بيلينت_بيتيست_تشيكيرس_فيكستور_فيكستور_تشيكير_باتش_أضف_ميساج": "pylint_pytest.checkers.fixture.FixtureChecker.patch_add_message",
    "بيلينت_بيتيست_تشيكيرس_فيكستور_فيكستور_تشيكير_فيسيت_ديكوراتورس": "pylint_pytest.checkers.fixture.FixtureChecker.visit_decorators",
    "بيلينت_بيتيست_تشيكيرس_فيكستور_فيكستور_تشيكير_فيسيت_فونكتيونديف": "pylint_pytest.checkers.fixture.FixtureChecker.visit_functiondef",
    "بيلينت_بيتيست_تشيكيرس_فيكستور_فيكستور_تشيكير_فيسيت_مودول": "pylint_pytest.checkers.fixture.FixtureChecker.visit_module",
    "بيلينت_بيتيست_تشيكيرس_فيكستور_فيكستور_كوليكتور": "pylint_pytest.checkers.fixture.FixtureCollector",
    "بيلينت_بيتيست_تشيكيرس_فيكستور_فيكستور_كوليكتور_بيتيست_سيسيونفينيش": "pylint_pytest.checkers.fixture.FixtureCollector.pytest_sessionfinish",
    "بيلينت_بيتيست_تشيكيرس_فيكستور_فيكستور_كوليكتور_بيتيست_كوليكتريبورت": "pylint_pytest.checkers.fixture.FixtureCollector.pytest_collectreport",
    "بيلينت_بيتيست_تشيكيرس_كلاس_اتر_لودير_كلاس_اتر_لودير": "pylint_pytest.checkers.class_attr_loader.ClassAttrLoader",
    "بيلينت_بيتيست_تشيكيرس_كلاس_اتر_لودير_كلاس_اتر_لودير_فيسيت_اسيجن": "pylint_pytest.checkers.class_attr_loader.ClassAttrLoader.visit_assign",
    "بيلينت_بيتيست_تشيكيرس_كلاس_اتر_لودير_كلاس_اتر_لودير_فيسيت_اسيجناتر": "pylint_pytest.checkers.class_attr_loader.ClassAttrLoader.visit_assignattr",
    "بيلينت_بيتيست_تشيكيرس_كلاس_اتر_لودير_كلاس_اتر_لودير_فيسيت_فونكتيونديف": "pylint_pytest.checkers.class_attr_loader.ClassAttrLoader.visit_functiondef",
    "بيلينت_بيتيست_ريجيستير": "pylint_pytest.register",
}

PYLINT_PYTEST_CONSTS = {
    "بيلينت_بيتيست_تشيكيرس_بيلينت_فيرسيون_MAJOR": "pylint_pytest.checkers.PYLINT_VERSION_MAJOR",
    "بيلينت_بيتيست_تشيكيرس_فيكستور_TYPE_تشيكينج": "pylint_pytest.checkers.fixture.TYPE_CHECKING",
    "بيلينت_بيتيست_تشيكيرس_فيكستور_ارجومينت_ARE_كيورد_ONLY": "pylint_pytest.checkers.fixture.ARGUMENT_ARE_KEYWORD_ONLY",
    "بيلينت_بيتيست_وتيلس_بيلينت_فيرسيون_MAJOR": "pylint_pytest.utils.PYLINT_VERSION_MAJOR",
}

IMPORT_MODULES = ['pylint_pytest', 'pylint_pytest.checkers', 'pylint_pytest.checkers.class_attr_loader', 'pylint_pytest.checkers.fixture', 'pylint_pytest.checkers.types', 'pylint_pytest.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pylint_pytest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLINT_PYTEST_HELP = [
    "# pylint_pytest - مكتبة pylint_pytest للغة APL",
]

_PYLINT_PYTEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylint_pytest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLINT_PYTEST_CONSTS:
        return PYLINT_PYTEST_CONSTS[word]
    if word in PYLINT_PYTEST_FUNCS:
        return PYLINT_PYTEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLINT_PYTEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLINT_PYTEST_TOKEN.sub(_pylint_pytest_replace, text)
