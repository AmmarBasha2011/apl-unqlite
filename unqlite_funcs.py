"""مولّد تلقائياً — مكتبة unqlite لـ APL.

مكتبة unqlite للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unqlite، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNQLITE_FUNCS = {
    "ونقليت_VM": "unqlite.VM",
    "ونقليت_VM_أغلق": "unqlite.VM.close",
    "ونقليت_VM_جلب_قيمة": "unqlite.VM.get_value",
    "ونقليت_VM_ريسيت": "unqlite.VM.reset",
    "ونقليت_VM_ضبط_قيم": "unqlite.VM.set_values",
    "ونقليت_VM_ضبط_قيمة": "unqlite.VM.set_value",
    "ونقليت_VM_كومبيل": "unqlite.VM.compile",
    "ونقليت_VM_يكسيكوت": "unqlite.VM.execute",
    "ونقليت_ترانساكتيون": "unqlite.Transaction",
    "ونقليت_كورسور": "unqlite.Cursor",
    "ونقليت_كورسور_آخر": "unqlite.Cursor.last",
    "ونقليت_كورسور_أول": "unqlite.Cursor.first",
    "ونقليت_كورسور_ابحث": "unqlite.Cursor.seek",
    "ونقليت_كورسور_احذف": "unqlite.Cursor.delete",
    "ونقليت_كورسور_التالي_ينتري": "unqlite.Cursor.next_entry",
    "ونقليت_كورسور_بريفياوس_ينتري": "unqlite.Cursor.previous_entry",
    "ونقليت_كورسور_ريسيت": "unqlite.Cursor.reset",
    "ونقليت_كورسور_فيتش_ونتيل": "unqlite.Cursor.fetch_until",
    "ونقليت_كورسور_قيمة": "unqlite.Cursor.value",
    "ونقليت_كورسور_مفتاح": "unqlite.Cursor.key",
    "ونقليت_كورسور_هل_فاليد": "unqlite.Cursor.is_valid",
    "ونقليت_كوليكتيون": "unqlite.Collection",
    "ونقليت_كوليكتيون_آخر_ريكورد_يد": "unqlite.Collection.last_record_id",
    "ونقليت_كوليكتيون_أسقط": "unqlite.Collection.drop",
    "ونقليت_كوليكتيون_إنشاء": "unqlite.Collection.create",
    "ونقليت_كوليكتيون_احذف": "unqlite.Collection.delete",
    "ونقليت_كوليكتيون_جلب_ستشيما": "unqlite.Collection.get_schema",
    "ونقليت_كوليكتيون_حدّث": "unqlite.Collection.update",
    "ونقليت_كوليكتيون_خطأ_سجل": "unqlite.Collection.error_log",
    "ونقليت_كوليكتيون_ريسيت_كورسور": "unqlite.Collection.reset_cursor",
    "ونقليت_كوليكتيون_ستور": "unqlite.Collection.store",
    "ونقليت_كوليكتيون_صفّي": "unqlite.Collection.filter",
    "ونقليت_كوليكتيون_ضبط_ستشيما": "unqlite.Collection.set_schema",
    "ونقليت_كوليكتيون_فيتش": "unqlite.Collection.fetch",
    "ونقليت_كوليكتيون_فيتش_كورينت": "unqlite.Collection.fetch_current",
    "ونقليت_كوليكتيون_كريتيون_تاريخ": "unqlite.Collection.creation_date",
    "ونقليت_كوليكتيون_كل": "unqlite.Collection.all",
    "ونقليت_كوليكتيون_كورينت_ريكورد_يد": "unqlite.Collection.current_record_id",
    "ونقليت_كوليكتيون_مكرر": "unqlite.Collection.iterator",
    "ونقليت_كوليكتيون_مكرر_2": "unqlite.CollectionIterator",
    "ونقليت_كوليكتيون_يكسيستس": "unqlite.Collection.exists",
    "ونقليت_كونتيكست": "unqlite.Context",
    "ونقليت_كونتيكست_بوش_نتيجة": "unqlite.Context.push_result",
    "ونقليت_ون_Q_ليت": "unqlite.UnQLite",
    "ونقليت_ون_Q_ليت_أغلق": "unqlite.UnQLite.close",
    "ونقليت_ون_Q_ليت_ألحق": "unqlite.UnQLite.append",
    "ونقليت_ون_Q_ليت_احذف": "unqlite.UnQLite.delete",
    "ونقليت_ون_Q_ليت_افتح": "unqlite.UnQLite.open",
    "ونقليت_ون_Q_ليت_بداية": "unqlite.UnQLite.begin",
    "ونقليت_ون_Q_ليت_ترانساكتيون": "unqlite.UnQLite.transaction",
    "ونقليت_ون_Q_ليت_حدّث": "unqlite.UnQLite.update",
    "ونقليت_ون_Q_ليت_خطأ": "unqlite.UnQLiteError",
    "ونقليت_ون_Q_ليت_ديسابل_اوتوكوميت": "unqlite.UnQLite.disable_autocommit",
    "ونقليت_ون_Q_ليت_رولباك": "unqlite.UnQLite.rollback",
    "ونقليت_ون_Q_ليت_ستور": "unqlite.UnQLite.store",
    "ونقليت_ون_Q_ليت_عشوائي_صحيح": "unqlite.UnQLite.random_int",
    "ونقليت_ون_Q_ليت_عشوائي_نص": "unqlite.UnQLite.random_string",
    "ونقليت_ون_Q_ليت_عناصر": "unqlite.UnQLite.items",
    "ونقليت_ون_Q_ليت_فلوش": "unqlite.UnQLite.flush",
    "ونقليت_ون_Q_ليت_فم": "unqlite.UnQLite.vm",
    "ونقليت_ون_Q_ليت_فيتش": "unqlite.UnQLite.fetch",
    "ونقليت_ون_Q_ليت_قيم": "unqlite.UnQLite.values",
    "ونقليت_ون_Q_ليت_كورسور": "unqlite.UnQLite.cursor",
    "ونقليت_ون_Q_ليت_كوليكتيون": "unqlite.UnQLite.collection",
    "ونقليت_ون_Q_ليت_كوميت": "unqlite.UnQLite.commit",
    "ونقليت_ون_Q_ليت_كوميت_عند_سوكسيس": "unqlite.UnQLite.commit_on_success",
    "ونقليت_ون_Q_ليت_ليب_فيرسيون": "unqlite.UnQLite.lib_version",
    "ونقليت_ون_Q_ليت_مدى": "unqlite.UnQLite.range",
    "ونقليت_ون_Q_ليت_مفاتيح": "unqlite.UnQLite.keys",
    "ونقليت_ون_Q_ليت_يكسيستس": "unqlite.UnQLite.exists",
}

UNQLITE_CONSTS = {
}

IMPORT_MODULES = ['unqlite']
IMPORT_CHECK = r"(?<![\w.])(?:unqlite)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNQLITE_HELP = [
    "# unqlite - مكتبة unqlite للغة APL",
]

_UNQLITE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unqlite_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNQLITE_CONSTS:
        return UNQLITE_CONSTS[word]
    if word in UNQLITE_FUNCS:
        return UNQLITE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNQLITE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNQLITE_TOKEN.sub(_unqlite_replace, text)
